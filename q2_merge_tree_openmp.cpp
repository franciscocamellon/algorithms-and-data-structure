#include <algorithm>
#include <atomic>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <random>
#include <string>
#include <vector>
#include <omp.h>

namespace fs = std::filesystem;

std::atomic<int> contador_arquivos{0};

std::string novo_nome_temp(const std::string& pasta, const std::string& prefixo) {
    int id = contador_arquivos.fetch_add(1);
    return pasta + "/" + prefixo + "_" + std::to_string(id) + ".txt";
}

std::vector<std::string> gerar_runs_ordenadas(const std::string& pasta, int quantidade_runs, int registros_por_run) {
    fs::create_directories(pasta);
    std::vector<std::string> arquivos;
    std::mt19937 gerador(42);
    std::uniform_int_distribution<int> dist(1, 10000000);

    for (int i = 0; i < quantidade_runs; i++) {
        std::vector<int> dados;
        dados.reserve(registros_por_run);

        for (int j = 0; j < registros_por_run; j++) {
            dados.push_back(dist(gerador));
        }
        std::sort(dados.begin(), dados.end());

        std::string nome = pasta + "/run_" + std::to_string(i) + ".txt";
        std::ofstream out(nome);
        for (int valor : dados) {
            out << valor << '\n';
        }
        arquivos.push_back(nome);
    }
    return arquivos;
}

void merge_arquivos(const std::string& a, const std::string& b, const std::string& saida) {
    std::ifstream fa(a);
    std::ifstream fb(b);
    std::ofstream out(saida);

    int va, vb;
    bool tem_a = static_cast<bool>(fa >> va);
    bool tem_b = static_cast<bool>(fb >> vb);

    while (tem_a && tem_b) {
        if (va <= vb) {
            out << va << '\n';
            tem_a = static_cast<bool>(fa >> va);
        } else {
            out << vb << '\n';
            tem_b = static_cast<bool>(fb >> vb);
        }
    }

    while (tem_a) {
        out << va << '\n';
        tem_a = static_cast<bool>(fa >> va);
    }
    while (tem_b) {
        out << vb << '\n';
        tem_b = static_cast<bool>(fb >> vb);
    }
}

std::string merge_tree_sequencial(std::vector<std::string> arquivos, const std::string& pasta_temp) {
    int nivel = 0;
    while (arquivos.size() > 1) {
        std::vector<std::string> proximo_nivel;
        for (size_t i = 0; i < arquivos.size(); i += 2) {
            if (i + 1 == arquivos.size()) {
                proximo_nivel.push_back(arquivos[i]);
            } else {
                std::string saida = novo_nome_temp(pasta_temp, "seq_n" + std::to_string(nivel));
                merge_arquivos(arquivos[i], arquivos[i + 1], saida);
                proximo_nivel.push_back(saida);
            }
        }
        arquivos = proximo_nivel;
        nivel++;
    }
    return arquivos[0];
}

std::string merge_tree_paralela_rec(const std::vector<std::string>& arquivos,
                                    int inicio,
                                    int fim,
                                    const std::string& pasta_temp) {
    if (inicio == fim) {
        return arquivos[inicio];
    }

    int meio = (inicio + fim) / 2;
    std::string esquerda;
    std::string direita;

    #pragma omp task shared(esquerda) firstprivate(inicio, meio, pasta_temp)
    {
        esquerda = merge_tree_paralela_rec(arquivos, inicio, meio, pasta_temp);
    }

    #pragma omp task shared(direita) firstprivate(meio, fim, pasta_temp)
    {
        direita = merge_tree_paralela_rec(arquivos, meio + 1, fim, pasta_temp);
    }

    #pragma omp taskwait

    std::string saida = novo_nome_temp(pasta_temp, "par");
    merge_arquivos(esquerda, direita, saida);
    return saida;
}

std::string merge_tree_paralela(const std::vector<std::string>& arquivos, const std::string& pasta_temp) {
    std::string resultado;

    #pragma omp parallel
    {
        #pragma omp single
        {
            resultado = merge_tree_paralela_rec(arquivos, 0, static_cast<int>(arquivos.size()) - 1, pasta_temp);
        }
    }
    return resultado;
}

bool arquivo_ordenado(const std::string& arquivo) {
    std::ifstream in(arquivo);
    int anterior, atual;
    if (!(in >> anterior)) {
        return true;
    }
    while (in >> atual) {
        if (atual < anterior) {
            return false;
        }
        anterior = atual;
    }
    return true;
}

int main() {
    const int quantidade_runs = 16;
    const int registros_por_run = 20000;
    const std::string pasta_base = "dados_q2";
    const std::string pasta_runs = pasta_base + "/runs";
    const std::string pasta_temp = pasta_base + "/temp";

    std::cout << "Limpando pasta base..." << std::endl;
    fs::remove_all(pasta_base);
    fs::create_directories(pasta_temp);

    std::cout << "Gerando runs ordenadas..." << std::endl;
    std::vector<std::string> runs = gerar_runs_ordenadas(pasta_runs, quantidade_runs, registros_por_run);

    std::cout << "Executando merge tree sequencial..." << std::endl;
    contador_arquivos = 0;
    double t1 = omp_get_wtime();
    std::string saida_seq = merge_tree_sequencial(runs, pasta_temp);
    double t2 = omp_get_wtime();

    std::cout << "Executando merge tree paralelo..." << std::endl;
    contador_arquivos = 0;
    double t3 = omp_get_wtime();
    std::string saida_par = merge_tree_paralela(runs, pasta_temp);
    double t4 = omp_get_wtime();

    std::cout << "Validando resultados..." << std::endl;

    double tempo_seq = t2 - t1;
    double tempo_par = t4 - t3;

    std::cout << "\n===== RESULTADOS =====\n";
    std::cout << "Quantidade de runs: " << quantidade_runs << '\n';
    std::cout << "Registros por run: " << registros_por_run << '\n';
    std::cout << "Threads OpenMP: " << omp_get_max_threads() << '\n';
    std::cout << "Tempo sequencial: " << tempo_seq << " s\n";
    std::cout << "Tempo paralelo: " << tempo_par << " s\n";
    std::cout << "Speedup: " << (tempo_seq / tempo_par) << "x\n";
    std::cout << "Saida sequencial ordenada? " << (arquivo_ordenado(saida_seq) ? "sim" : "nao") << '\n';
    std::cout << "Saida paralela ordenada? " << (arquivo_ordenado(saida_par) ? "sim" : "nao") << '\n';

    return 0;
}
