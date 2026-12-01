/* Export the benchmark couplings, root and a directional derivative using
   Martin--Robertson SMDR 1.3. See the accompanying note for the build command. */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include "smdr.h"

static long double residual(void)
{
    long double x = sqrtl(SMDR_yd / SMDR_ys);
    long double z = sqrtl(SMDR_yd / SMDR_yb);
    return 1 + x*x + z*z - 4*(x + z + x*z);
}

static long double pion_residual(void)
{
    /* Positive cone and trace: z_b = 1 + sqrt(2) cos(delta + 2pi/3). */
    long double product = powl(130.56L/(2*313.850L), 1.5L);
    long double delta = acosl((2*product + 1)/sqrtl(2))/3;
    long double angle = 2*acosl(-1)/3;
    long double zb = 1 + sqrtl(2)*cosl(delta + angle);
    long double zs = 1 + sqrtl(2)*cosl(delta - angle);
    return SMDR_yb/SMDR_ys - (zs/zb)*(zs/zb);
}

static long double root(int order, long double (*f)(void), long double lo, long double hi)
{
    SMDR_RGeval_SM(lo, order);
    long double f_lo = f();
    SMDR_RGeval_SM(hi, order);
    if (f_lo <= 0 || f() >= 0) {
        fputs("Expected a downward crossing in the benchmark bracket.\n", stderr);
        exit(EXIT_FAILURE);
    }
    for (int i = 0; i < 48; ++i) {
        long double mid = sqrtl(lo*hi);
        SMDR_RGeval_SM(mid, order);
        if (f() > 0) lo = mid;
        else hi = mid;
    }
    return sqrtl(lo*hi);
}

static void row(const char *label, long double scale, int order)
{
    SMDR_RGeval_SM(scale, order);
    long double values[] = {SMDR_gp, SMDR_g, SMDR_g3, SMDR_yu, SMDR_yc, SMDR_yt,
                            SMDR_yd, SMDR_ys, SMDR_yb, SMDR_ye, SMDR_ymu, SMDR_ytau};
    printf("%s %d %.14Le", label, order, scale);
    for (size_t i = 0; i < sizeof values / sizeof values[0]; ++i)
        printf(" %.14Le", values[i]);
    putchar('\n');
}

int main(int argc, char **argv)
{
    if (argc != 2) {
        fputs("Usage: inverse_koide_smdr ReferenceModel.dat\n", stderr);
        return EXIT_FAILURE;
    }
    SMDR_Read_Model_File(argv[1]);
    puts("# label order Q_GeV gp g g3 yu yc yt yd ys yb ye ymu ytau");
    long double scales[] = {91.1876L, 172.4L, 1e3L, 3e3L, 1e4L, 1e5L,
                            2.8e5L, 1e6L, 1e16L, 1.22e19L};
    for (size_t i = 0; i < sizeof scales / sizeof scales[0]; ++i)
        row("SM", scales[i], 5);
    row("pion_ratio", root(5, pion_residual, 100, 1000), 5);
    row("root_1", root(1, residual, 1e3L, 1e8L), 1);
    long double central = root(5, residual, 1e3L, 1e8L);
    row("root_5", central, 5);
    row("slope_lo", central*expl(-0.001L), 5);
    row("slope_hi", central*expl(+0.001L), 5);
    long double ys = SMDR_ys_in;
    SMDR_ys_in = ys*expl(-0.0001L);
    row("ys_lo", root(5, residual, 1e3L, 1e8L), 5);
    SMDR_ys_in = ys*expl(+0.0001L);
    row("ys_hi", root(5, residual, 1e3L, 1e8L), 5);
    return EXIT_SUCCESS;
}
