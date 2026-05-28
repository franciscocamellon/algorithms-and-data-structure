#include <cmath>
#include <iostream>
#include <random>
#include <vector>
#include <omp.h>

struct Ponto {
    double x;
    double y;
    int id;
};

struct QuadNode {
    double x_min, x_max, y_min, y_max;
    std::vector<Ponto> pontos;
    QuadNode* filhos[4]; // 0=NW, 1=NE, 2=SW, 3=SE
    bool folha;

    QuadNode(double xmin, double xmax, double ymin, double ymax)
        : x_min(xmin), x_max(xmax), y_min(ymin), y_max(ymax), folha(true) {
        for (int i = 0; i < 4; i++) filhos[i] = nullptr;
    }

    ~QuadNode() {
        for (int i = 0; i < 4; i++) delete filhos[i];
    }
};

const int CAPACIDADE = 50;
const int MAX_PROFUNDIDADE = 14;
const int TASK_CUTOFF = 500;

std::vector<Ponto> gerar_particulas(int quantidade) {
    std::vector<Ponto> pontos;
    pontos.reserve(quantidade);

    std::mt19937 gerador(42);
    std::uniform_real_distribution<double> dist(0.0, 1000.0);

    for (int i = 0; i < quantidade; i++) {
        pontos.push_back({dist(gerador), dist(gerador), i});
    }
    return pontos;
}

int escolher_quadrante(const Ponto& p, double meio_x, double meio_y) {
    if (p.x <= meio_x && p.y > meio_y) return 0;  // NW
    if (p.x >  meio_x && p.y > meio_y) return 1;  // NE
    if (p.x <= meio_x && p.y <= meio_y) return 2; // SW
    return 3;                                     // SE
}

void limites_quadrante(int q, double xmin, double xmax, double ymin, double ymax,
                       double& nxmin, double& nxmax, double& nymin, double& nymax) {
    double mx = (xmin + xmax) / 2.0;
    double my = (ymin + ymax) / 2.0;

    if (q == 0) { nxmin = xmin; nxmax = mx;   nymin = my;   nymax = ymax; } // NW
    if (q == 1) { nxmin = mx;   nxmax = xmax; nymin = my;   nymax = ymax; } // NE
    if (q == 2) { nxmin = xmin; nxmax = mx;   nymin = ymin; nymax = my;   } // SW
    if (q == 3) { nxmin = mx;   nxmax = xmax; nymin = ymin; nymax = my;   } // SE
}

QuadNode* construir_quadtree_rec(const std::vector<Ponto>& pontos,
                                 double xmin, double xmax, double ymin, double ymax,
                                 int profundidade) {
    QuadNode* no = new QuadNode(xmin, xmax, ymin, ymax);

    if ((int)pontos.size() <= CAPACIDADE || profundidade >= MAX_PROFUNDIDADE) {
        no->pontos = pontos;
        return no;
    }

    no->folha = false;
    double mx = (xmin + xmax) / 2.0;
    double my = (ymin + ymax) / 2.0;

    std::vector<Ponto> grupos[4];
    for (int i = 0; i < 4; i++) grupos[i].reserve(pontos.size() / 4 + 1);

    for (const Ponto& p : pontos) {
        grupos[escolher_quadrante(p, mx, my)].push_back(p);
    }

    #pragma omp taskgroup
    {
        for (int q = 0; q < 4; q++) {
            if (grupos[q].empty()) continue;

            double nxmin, nxmax, nymin, nymax;
            limites_quadrante(q, xmin, xmax, ymin, ymax, nxmin, nxmax, nymin, nymax);
            bool criar_task = (int)grupos[q].size() > TASK_CUTOFF;

            #pragma omp task shared(no, grupos) firstprivate(q, nxmin, nxmax, nymin, nymax, profundidade) if(criar_task)
            {
                no->filhos[q] = construir_quadtree_rec(grupos[q], nxmin, nxmax, nymin, nymax, profundidade + 1);
            }
        }
    }

    return no;
}

QuadNode* construir_quadtree(const std::vector<Ponto>& pontos) {
    QuadNode* raiz = nullptr;

    #pragma omp parallel
    {
        #pragma omp single
        {
            raiz = construir_quadtree_rec(pontos, 0.0, 1000.0, 0.0, 1000.0, 0);
        }
    }
    return raiz;
}

bool circulo_intercepta_no(const Ponto& centro, double raio, const QuadNode* no) {
    double x_proximo = std::max(no->x_min, std::min(centro.x, no->x_max));
    double y_proximo = std::max(no->y_min, std::min(centro.y, no->y_max));
    double dx = centro.x - x_proximo;
    double dy = centro.y - y_proximo;
    return (dx * dx + dy * dy) <= raio * raio;
}

void buscar_vizinhos(const QuadNode* no, const Ponto& centro, double raio, int& encontrados) {
    if (!no || !circulo_intercepta_no(centro, raio, no)) {
        return;
    }

    if (no->folha) {
        double r2 = raio * raio;
        for (const Ponto& p : no->pontos) {
            double dx = p.x - centro.x;
            double dy = p.y - centro.y;
            if (dx * dx + dy * dy <= r2) {
                encontrados++;
            }
        }
    } else {
        for (int i = 0; i < 4; i++) {
            buscar_vizinhos(no->filhos[i], centro, raio, encontrados);
        }
    }
}

int contar_pontos(const QuadNode* no) {
    if (!no) return 0;
    if (no->folha) return (int)no->pontos.size();
    int total = 0;
    for (int i = 0; i < 4; i++) total += contar_pontos(no->filhos[i]);
    return total;
}

long long consulta_quadtree_todos(const QuadNode* raiz, const std::vector<Ponto>& pontos, double raio) {
    long long total_vizinhos = 0;

    #pragma omp parallel for schedule(dynamic) reduction(+:total_vizinhos)
    for (int i = 0; i < (int)pontos.size(); i++) {
        int encontrados = 0;
        buscar_vizinhos(raiz, pontos[i], raio, encontrados);
        total_vizinhos += encontrados;
    }

    return total_vizinhos;
}

long long consulta_forca_bruta_amostra(const std::vector<Ponto>& pontos, int amostra, double raio) {
    long long total = 0;
    double r2 = raio * raio;

    for (int i = 0; i < amostra; i++) {
        int encontrados = 0;
        for (const Ponto& p : pontos) {
            double dx = p.x - pontos[i].x;
            double dy = p.y - pontos[i].y;
            if (dx * dx + dy * dy <= r2) encontrados++;
        }
        total += encontrados;
    }
    return total;
}

long long consulta_quadtree_amostra(const QuadNode* raiz, const std::vector<Ponto>& pontos, int amostra, double raio) {
    long long total = 0;
    for (int i = 0; i < amostra; i++) {
        int encontrados = 0;
        buscar_vizinhos(raiz, pontos[i], raio, encontrados);
        total += encontrados;
    }
    return total;
}

int main() {
    const int quantidade = 100000;
    const int amostra = 1000;
    const double raio = 5.0;

    std::vector<Ponto> pontos = gerar_particulas(quantidade);

    double t1 = omp_get_wtime();
    QuadNode* raiz = construir_quadtree(pontos);
    double t2 = omp_get_wtime();

    double t3 = omp_get_wtime();
    long long total_vizinhos = consulta_quadtree_todos(raiz, pontos, raio);
    double t4 = omp_get_wtime();

    double t5 = omp_get_wtime();
    long long brute_amostra = consulta_forca_bruta_amostra(pontos, amostra, raio);
    double t6 = omp_get_wtime();

    long long qt_amostra = consulta_quadtree_amostra(raiz, pontos, amostra, raio);

    std::cout << "Particulas geradas: " << quantidade << '\n';
    std::cout << "Pontos contados na quadtree: " << contar_pontos(raiz) << '\n';
    std::cout << "Threads OpenMP: " << omp_get_max_threads() << '\n';
    std::cout << "Tempo de construcao da quadtree: " << (t2 - t1) << " s\n";
    std::cout << "Tempo de consulta paralela para todas as particulas: " << (t4 - t3) << " s\n";
    std::cout << "Total de vizinhos encontrados: " << total_vizinhos << '\n';
    std::cout << "Tempo da forca bruta para " << amostra << " particulas: " << (t6 - t5) << " s\n";
    std::cout << "Resultado da amostra por forca bruta: " << brute_amostra << '\n';
    std::cout << "Resultado da amostra por quadtree: " << qt_amostra << '\n';
    std::cout << "Amostra confere? " << (brute_amostra == qt_amostra ? "sim" : "nao") << '\n';

    delete raiz;
    return 0;
}
