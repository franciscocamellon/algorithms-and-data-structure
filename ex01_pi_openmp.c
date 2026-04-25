#include <stdio.h>
#include <omp.h>

int main(void) {
    const long num_passos = 100000000L;
    const double passo = 1.0 / (double) num_passos;

    double sum = 0.0;
    double x;
    double t_ini = omp_get_wtime();

    #pragma omp parallel for reduction(+:sum) private(x) schedule(static)
    for (long i = 0; i < num_passos; i++) {
        x = (i + 0.5) * passo;
        sum += 4.0 / (1.0 + x * x);
    }

    double pi = sum * passo;
    double t_fim = omp_get_wtime();

    printf("Pi aproximado = %.15f\n", pi);
    printf("Passos        = %ld\n", num_passos);
    printf("Threads max   = %d\n", omp_get_max_threads());
    printf("Tempo         = %.4f s\n", t_fim - t_ini);

    return 0;
}