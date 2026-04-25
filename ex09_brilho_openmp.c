/*
 * Exercicio 9 - Ajuste de brilho em matriz 10000 x 10000 com OpenMP
 *
 * Compara tempo serial x paralelo aplicando o mesmo offset a cada
 * elemento da matriz. Usa aritmetica saturada para manter 0..255.
 *
 * Compilacao: gcc -O2 -fopenmp ex09_brilho_openmp.c -o ex09_brilho
 * Execucao:   OMP_NUM_THREADS=4 ./ex09_brilho
 */

#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <omp.h>

#define N 10000
#define BRILHO 30

/* Saturacao [0, 255] */
static inline unsigned char clamp(int v) {
    if (v < 0)   return 0;
    if (v > 255) return 255;
    return (unsigned char) v;
}

int main(void) {
    /* Matriz alocada no heap (10000*10000 = 100 MB em uchar). */
    unsigned char *img = (unsigned char *) malloc((size_t) N * N);
    if (!img) { perror("malloc"); return 1; }

    /* Preenche com valores pseudo-aleatorios. */
    srand(42);
    for (long k = 0; k < (long) N * N; k++) {
        img[k] = (unsigned char) (rand() & 0xFF);
    }

    /* ---------- Versao serial ---------- */
    double t0 = omp_get_wtime();
    for (int i = 0; i < N; i++) {
        for (int j = 0; j < N; j++) {
            img[(long) i * N + j] = clamp(img[(long) i * N + j] + BRILHO);
        }
    }
    double ts = omp_get_wtime() - t0;

    /* Desfaz para repetir o teste em paralelo (resultado equivalente). */
    for (long k = 0; k < (long) N * N; k++) {
        img[k] = clamp(img[k] - BRILHO);
    }

    /* ---------- Versao paralela ----------
     * shared(img, BRILHO) - matriz e constante visiveis por todos.
     * private(i, j)       - cada thread tem seus proprios indices.
     * collapse nao e necessario: distribuir o loop externo ja oferece
     * paralelismo de sobra (N = 10000 linhas).
     */
    t0 = omp_get_wtime();
    int i, j;
    #pragma omp parallel for shared(img) private(i, j) schedule(static)
    for (i = 0; i < N; i++) {
        for (j = 0; j < N; j++) {
            img[(long) i * N + j] = clamp(img[(long) i * N + j] + BRILHO);
        }
    }
    double tp = omp_get_wtime() - t0;

    printf("Matriz       : %d x %d\n", N, N);
    printf("Brilho       : +%d\n", BRILHO);
    printf("Threads max  : %d\n", omp_get_max_threads());
    printf("Tempo serial : %.4f s\n", ts);
    printf("Tempo paralel: %.4f s\n", tp);
    printf("Speedup      : %.2fx\n", ts / tp);

    free(img);
    return 0;
}
