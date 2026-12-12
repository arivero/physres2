// Cover all sorted sextuples modulo scale and overall sign.
// Build with g++ -std=c++17 -O3 -ftrapv global.cpp -o /tmp/porter-global
// No floating point, fitting, interval libraries, or input files.
#include <algorithm>
#include <array>
#include <iostream>
#include <stdexcept>

using Z = __int128_t;
using Vec = std::array<Z, 6>;
using Triple = std::array<int, 3>;
constexpr Z N = Z(1) << 26;
constexpr Z B = 30'000'000'000'000LL;
constexpr Z unit = 1'000'000'000;
constexpr Z radius = 10'000;
constexpr Z threshold_unit = 1'000'000'000'000LL;

constexpr Z sq(Z x) { return x * x; }
Z mag(Z x) { return x >= 0 ? x : -x; }

std::array<Triple, 20> triples() {
    std::array<Triple, 20> result{};
    int n = 0;
    for (int i = 0; i < 6; ++i)
        for (int j = i + 1; j < 6; ++j)
            for (int k = j + 1; k < 6; ++k)
                result.at(n++) = {i, j, k};
    if (n != 20) throw std::logic_error("wrong triple count");
    return result;
}

const auto all = triples();

// Box coordinates are c_i + w_i t_i with |t_i| <= 1. The factor 2N
// drops out. Add affine lower bounds on B^2 times the squared errors
// before minimizing the affine sum over the box.
Z lower(const Vec &c, const Vec &w) {
    Vec grad{};
    Z bound = 0;
    for (auto a : all) {
        auto [i, j, k] = a;
        Z s = c[i] + c[j] + c[k];
        Z h = w[i] + w[j] + w[k];
        // Near a singularity one triple can exclude the entire box.
        Z least = 0;
        for (int m : a) least += sq(std::max(Z(0), mag(c[m])-w[m]));
        if (3*least > 5*sq(mag(s)+h)) return sq(B);

        // A dropped square contributes at least zero.
        if (mag(s) <= 2*h) continue;
        Z u = sq(c[i]) + sq(c[j]) + sq(c[k]);
        Z n = B*u/sq(s);
        if (n > 2*B) continue;
        Z p = n - 2*B/3;
        Z error = B*u - n*sq(s);
        Vec slope{};
        Z span = 0;
        for (int m : a) {
            Z r = 2*(B*c[m]-n*s)*w[m];
            slope[m] = r/sq(s);  // signed division rounds toward zero
            error += mag(r-sq(s)*slope[m]);
            span += mag(slope[m]);
        }
        error += B*(sq(w[i])+sq(w[j])+sq(w[k])) + n*sq(h)
                 + (2*mag(s)+h)*h*span;
        Z den = sq(mag(s)-h);
        Z delta = (error+den-1)/den;
        if (delta >= mag(p)) continue;
        Z lambda = p > 0 ? p-delta : p+delta;
        bound += sq(lambda);
        for (int m : a) grad[m] += 2*lambda*slope[m];
    }
    for (Z g : grad) bound -= mag(g);
    return bound;
}

struct Proof {
    Vec centre;
    Z threshold;
    long long boxes = 0, inside = 0;
    int deepest = 0;

    void cover(Vec lo, Vec hi, int depth = 0) {
        ++boxes;
        deepest = std::max(deepest, depth);
        // Only sorted points need coverage. Prune impossible coordinates.
        for (int i = 1; i < 6; ++i) lo[i] = std::max(lo[i], lo[i-1]);
        for (int i = 4; i >= 0; --i) hi[i] = std::min(hi[i], hi[i+1]);
        Vec c, w;
        int split = 0;
        bool local = true;
        for (int i = 0; i < 6; ++i) {
            if (lo[i] > hi[i]) return;
            if (lo[i]*unit < N*(centre[i]-radius) ||
                hi[i]*unit > N*(centre[i]+radius)) local = false;
            c[i] = lo[i]+hi[i];
            w[i] = hi[i]-lo[i];
            if (w[i] > w[split]) split = i;
        }
        if (local) { ++inside; return; }
        if (lower(c, w) > threshold*(sq(B)/threshold_unit)) return;
        if (w[split] < 2) throw std::logic_error("box unresolved");
        Z mid = lo[split] + w[split]/2;
        Vec left = hi, right = lo;
        left[split] = right[split] = mid;
        cover(lo, left, depth+1);
        cover(right, hi, depth+1);
    }

    void run(Z a) {
        cover({a,a,a,a,a,N}, {N,N,N,N,N,N});
        if (!inside) throw std::logic_error("no local boxes");
        std::cout << boxes << " boxes, " << inside << " within enclosure, depth "
                  << deepest << '\n';
    }
};

int main() {
    static_assert(sq(B) % threshold_unit == 0);
    Proof signed_case{{-4184622,57120128,57120128,171638524,357679988,unit},
                      380990737460LL};
    Proof positive_case{{0,41757668,68622244,171753028,358610787,unit},
                        381916249130LL};
    signed_case.run(-N);
    positive_case.run(0);
}
