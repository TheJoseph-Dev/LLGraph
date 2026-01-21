#ifndef DOT_H
#define DOT_H
#include <iostream>
#include <fstream>
#include "Consts.h"

class DOT {
public:
    static void Save(const int graph[maxN][maxN]) {
        std::ofstream dotfile("lldgraph.dot");
        if (!dotfile.is_open()) {
            std::cerr << "ERROR: COULD NOT OPEN DOT FILE\n";
            return;
        }
        dotfile << "digraph G {\n";
        for(int i = 0; i < maxN; i++)
            dotfile << i+1 << " [label=\"" << langs[i] << "\"];\n";
        for(int i = 0; i < maxN; i++)
            for(int j = 0; j < maxN; j++)
                if(graph[i][j])
                    dotfile << i+1 << " -> " << j+1 << " [label=\"" << graph[i][j] << "\"];\n";
        dotfile << "}\n";
    };

    static void Load(int graph[maxN][maxN]) {
        std::ifstream dotfile("lldgraph.dot");
        if (!dotfile.is_open()) {
            std::cerr << "ERROR: COULD NOT OPEN DOT FILE\n";
            return;
        }

        for (int i = 0; i < maxN; i++)
            graph[i][i] = 0;

        std::string line;
        while (std::getline(dotfile, line)) {
            int from, to, weight;
            if (sscanf(line.c_str(), "%d -> %d [label=\"%d\"];", &from, &to, &weight) == 3)
                graph[from - 1][to - 1] = weight;
        }
    };
};
#endif