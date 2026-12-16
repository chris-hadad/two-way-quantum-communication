#include "costs.hpp"
#include <iomanip>
#include <iostream>
#include <string_view>

namespace {
using namespace costs;
using detail::reject;

template<std::size_t Count>
bool readFields(std::istream& input, std::array<I,Count>& w) {
    char line[16384];
    input.getline(line,sizeof line);
    if (input.bad()) reject("I/O error");
    if (input.eof()) {
        if (input.gcount()) reject("unterminated line");
        return false;
    }
    if (!input || input.gcount()<1) reject("overlong line or read failure");
    std::string_view s(line,std::size_t(input.gcount()-1));
    auto space = [](char c) {
        return c==' ' || c=='\t' || c=='\r' || c=='\v' || c=='\f';
    };
    std::size_t n=0, j=0;
    while (j<s.size()) {
        if (space(s[j])) {
            ++j;
            continue;
        }
        if (n==Count) reject("extra field");
        bool negative = s[j]=='-';
        if (negative && (++j==s.size() || space(s[j]))) reject("empty signed integer");
        I amount=0;
        do {
            char c=s[j++];
            if (c<'0' || c>'9' || amount>100*detail::V/10) reject("invalid integer");
            amount=amount*10+(c-'0');
        } while (j<s.size() && !space(s[j]));
        if (amount>100*detail::V) reject("integer out of range");
        w[n++]=negative ? -amount : amount;
    }
    if (n!=Count) reject("wrong field count");
    return true;
}
} // namespace

int main(int argc, char** argv) {
    using namespace costs;
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    I rows=0, failed=0, nodes=0, steps=0, line=1;
    try {
        bool screen = argc==2 && std::string_view(argv[1])=="--screen";
        if (!(argc==1 || screen)) reject("usage: costs [--screen]");
        std::array<I,21> header;
        if (!readFields(std::cin,header)) reject("missing header");
        Params params;
        Kernel k;
        H h;
        std::copy_n(header.begin(),5,params.begin());
        std::copy_n(header.begin()+5,10,k.begin());
        std::copy_n(header.begin()+16,5,h.begin());
        const Verifier verifier(params,k,header[15],h);
        Fields fields;
        for (;;) {
            ++line;
            if (!readFields(std::cin,fields)) break;
            if (++rows>100000000) reject("row limit");
            auto r=verifier.check(fields);
            nodes+=r.nodes;
            steps+=r.steps;
            if (!r.ok) {
                ++failed;
                std::cout << "NO " << rows << '\n';
                std::cerr << "Row " << rows << " after " << r.nodes << " nodes, "
                          << r.steps << " steps: " << r.reason << '\n';
                if (r.reason!="node limit" && r.nodes) {
                    std::cerr << std::setprecision(12) << "Estimated excess "
                              << r.excess << ", f";
                    for (double x : r.f) std::cerr << ' ' << x;
                    std::cerr << ", choices (3r + increment index)";
                    for (int c : r.representative) std::cerr << ' ' << c;
                    std::cerr << '\n';
                }
                if (!screen) return 1;
            } else {
                std::cout << "OK " << rows << ' ' << r.nodes << ' ' << r.steps
                          << ' ' << r.surplus << '\n';
            }
            if (!std::cout) reject("output error");
        }
        if (!rows) reject("no data rows");
        std::cout << "SUMMARY " << rows << ' ' << failed << ' ' << nodes << ' ' << steps << '\n';
        std::cout.flush();
        if (!std::cout) reject("output error");
        return failed ? 1 : 0;
    } catch (const std::exception& ex) {
        std::cerr << "Input or verifier error on line " << line << ": " << ex.what() << '\n';
        return 2;
    }
}
