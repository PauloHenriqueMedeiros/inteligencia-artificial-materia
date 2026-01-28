# Paulo Henrique Medeiros - a2387557

from collections import deque # Função que permite criar uma lis
import networkx as nx # Bibliotecas OPCIONAIS para plotar os grafos
import matplotlib.pyplot as plt # Bibliotecas OPCIONAIS para plotar os grafos
import heapq # Função para manipular Heaps


class Capital:
    def __init__(self, nome, vizinhos):
        self.nome = nome
        self.vizinhos = vizinhos

# Dicionário com as capitais e seus vizinhos ( os filhos estão em ordem alfabetica)
listaDeCapitais = {
    "Porto Alegre": Capital("Porto Alegre", {
        "Florianópolis": 476
    }),
    "Florianópolis": Capital("Florianópolis", {
        "Curitiba": 300,
        "Porto Alegre": 476
    }),
    "Curitiba": Capital("Curitiba", {
        "Campo Grande": 991,
        "Florianópolis": 300,
        "São Paulo": 408
    }),
    "São Paulo": Capital("São Paulo", {
        "Belo Horizonte": 586,
        "Campo Grande": 1014,
        "Curitiba": 408,
        "Rio de Janeiro": 429
    }),
    "Campo Grande": Capital("Campo Grande", {
        "Belo Horizonte": 1453,
        "Cuiabá": 559,
        "Curitiba": 991,
        "Goiânia": 935,
        "São Paulo": 1014
    }),
    "Belo Horizonte": Capital("Belo Horizonte", {
        "Campo Grande": 1453,
        "Goiânia": 906,
        "Rio de Janeiro": 434,
        "Salvador": 1372,
        "São Paulo": 586,
        "Vitória": 524
    }),
    "Rio de Janeiro": Capital("Rio de Janeiro", {
        "Belo Horizonte": 434,
        "São Paulo": 429,
        "Vitória": 521
    }),
    "Vitória": Capital("Vitória", {
        "Belo Horizonte": 524,
        "Rio de Janeiro": 521,
        "Salvador": 839
    }),
    "Salvador": Capital("Salvador", {
        "Aracaju": 277,
        "Belo Horizonte": 1372,
        "Goiânia": 1643,
        "Maceió": 475,
        "Palmas": 1454,
        "Recife": 839,
        "Teresina": 1163,
        "Vitória": 839
    }),
    "Aracaju": Capital("Aracaju", {
        "Maceió": 294,
        "Salvador": 277
    }),
    "Maceió": Capital("Maceió", {
        "Aracaju": 294,
        "Recife": 285,
        "Salvador": 475
    }),
    "Recife": Capital("Recife", {
        "Fortaleza": 800,
        "João Pessoa": 104,
        "Maceió": 285,
        "Salvador": 839,
        "Teresina": 1137
    }),
    "João Pessoa": Capital("João Pessoa", {
        "Fortaleza": 688,
        "Natal": 151,
        "Recife": 104
    }),
    "Natal": Capital("Natal", {
        "Fortaleza": 537,
        "João Pessoa": 151
    }),
    "Fortaleza": Capital("Fortaleza", {
        "João Pessoa": 688,
        "Natal": 537,
        "Recife": 800,
        "Teresina": 634
    }),
    "Teresina": Capital("Teresina", {
        "Fortaleza": 634,
        "Palmas": 1401,
        "Recife": 1137,
        "Salvador": 1163,
        "São Luís": 446
    }),
    "São Luís": Capital("São Luís", {
        "Belém": 806,
        "Palmas": 1386,
        "Teresina": 446
    }),
    "Palmas": Capital("Palmas", {
        "Belém": 973,
        "Cuiabá": 1029,
        "Goiânia": 874,
        "Salvador": 1454,
        "São Luís": 1386,
        "Teresina": 1401
    }),
    "Goiânia": Capital("Goiânia", {
        "Belo Horizonte": 906,
        "Brasília": 209,
        "Campo Grande": 935,
        "Cuiabá": 934,
        "Palmas": 874,
        "Salvador": 1643
    }),
    "Brasília": Capital("Brasília", {
        "Belo Horizonte": 716,
        "Goiânia": 209
    }),
    "Cuiabá": Capital("Cuiabá", {
        "Belém": 1942,
        "Campo Grande": 559,
        "Goiânia": 934,
        "Palmas": 1029,
        "Porto Velho": 1137
    }),
    "Porto Velho": Capital("Porto Velho", {
        "Cuiabá": 1137,
        "Manaus": 901,
        "Rio Branco": 544
    }),
    "Rio Branco": Capital("Rio Branco", {
        "Manaus": 1445,
        "Porto Velho": 544
    }),
    "Manaus": Capital("Manaus", {
        "Belém": 1292,
        "Boa Vista": 661,
        "Cuiabá": 1453,
        "Porto Velho": 901,
        "Rio Branco": 1445
    }),
    "Belém": Capital("Belém", {
        "Boa Vista": 1886,
        "Cuiabá": 1942,
        "Macapá": 803,
        "Manaus": 1292,
        "Palmas": 973,
        "São Luís": 806
    }),
    "Boa Vista": Capital("Boa Vista", {
        "Belém": 1886,
        "Manaus": 661
    }),
    "Macapá": Capital("Macapá", {
        "Belém": 803
    })
}

heuristicas = {
    "Aracaju": {
        "Aracaju": 0, "Belém": 1641, "Belo Horizonte": 1248, "Boa Vista": 3022, "Brasília": 1292,
        "Campo Grande": 2155, "Cuiabá": 2121, "Curitiba": 2061, "Florianópolis": 2207, "Fortaleza": 815,
        "Goiânia": 1461, "João Pessoa": 486, "Macapá": 1967, "Maceió": 201, "Manaus": 2673, "Natal": 604,
        "Palmas": 1235, "Porto Alegre": 2580, "Porto Velho": 2946, "Recife": 398, "Rio Branco": 3359,
        "Rio de Janeiro": 1482, "Salvador": 277, "São Luís": 1226, "São Paulo": 1731, "Teresina": 903,
        "Vitória": 1102
    },
    "Belém": {
        "Aracaju": 1641, "Belém": 0, "Belo Horizonte": 2111, "Boa Vista": 1432, "Brasília": 1592,
        "Campo Grande": 2212, "Cuiabá": 1778, "Curitiba": 2665, "Florianópolis": 2904, "Fortaleza": 1133,
        "Goiânia": 1693, "João Pessoa": 1636, "Macapá": 329, "Maceió": 1680, "Manaus": 1292, "Natal": 1550,
        "Palmas": 973, "Porto Alegre": 3188, "Porto Velho": 1886, "Recife": 1676, "Rio Branco": 2333,
        "Rio de Janeiro": 2450, "Salvador": 1687, "São Luís": 481, "São Paulo": 2463, "Teresina": 750,
        "Vitória": 2275
    },
    "Belo Horizonte": {
        "Aracaju": 1248, "Belém": 2111, "Belo Horizonte": 0, "Boa Vista": 3117, "Brasília": 624,
        "Campo Grande": 1118, "Cuiabá": 1372, "Curitiba": 820, "Florianópolis": 973, "Fortaleza": 1893,
        "Goiânia": 666, "João Pessoa": 1726, "Macapá": 2349, "Maceió": 1439, "Manaus": 2556, "Natal": 1831,
        "Palmas": 1178, "Porto Alegre": 1341, "Porto Velho": 2477, "Recife": 1639, "Rio Branco": 2786,
        "Rio de Janeiro": 339, "Salvador": 964, "São Luís": 1932, "São Paulo": 489, "Teresina": 1652,
        "Vitória": 378
    },
    "Boa Vista": {
        "Aracaju": 3022, "Belém": 1432, "Belo Horizonte": 3117, "Boa Vista": 0, "Brasília": 2496,
        "Campo Grande": 2667, "Cuiabá": 2107, "Curitiba": 3370, "Florianópolis": 3620, "Fortaleza": 2562,
        "Goiânia": 2503, "João Pessoa": 3067, "Macapá": 1110, "Maceió": 3089, "Manaus": 661, "Natal": 2983,
        "Palmas": 1988, "Porto Alegre": 3785, "Porto Velho": 1335, "Recife": 3103, "Rio Branco": 1626,
        "Rio de Janeiro": 3428, "Salvador": 3009, "São Luís": 1913, "São Paulo": 3300, "Teresina": 2169,
        "Vitória": 3394
    },
    "Brasília": {
        "Aracaju": 1292, "Belém": 1592, "Belo Horizonte": 624, "Boa Vista": 2496, "Brasília": 0,
        "Campo Grande": 878, "Cuiabá": 873, "Curitiba": 1081, "Florianópolis": 1314, "Fortaleza": 1687,
        "Goiânia": 173, "João Pessoa": 1716, "Macapá": 1791, "Maceió": 1485, "Manaus": 1932, "Natal": 1775,
        "Palmas": 620, "Porto Alegre": 1619, "Porto Velho": 1900, "Recife": 1657, "Rio Branco": 2246,
        "Rio de Janeiro": 933, "Salvador": 1060, "São Luís": 1524, "São Paulo": 873, "Teresina": 1313,
        "Vitória": 947
    },
    "Campo Grande": {
        "Aracaju": 2155, "Belém": 2212, "Belo Horizonte": 1118, "Boa Vista": 2667, "Brasília": 878,
        "Campo Grande": 0, "Cuiabá": 559, "Curitiba": 780, "Florianópolis": 1007, "Fortaleza": 2547,
        "Goiânia": 705, "João Pessoa": 2593, "Macapá": 2309, "Maceió": 2352, "Manaus": 2013, "Natal": 2654,
        "Palmas": 1320, "Porto Alegre": 1119, "Porto Velho": 1634, "Recife": 2530, "Rio Branco": 1827,
        "Rio de Janeiro": 1212, "Salvador": 1905, "São Luís": 2284, "São Paulo": 894, "Teresina": 2132,
        "Vitória": 1490
    },
    "Cuiabá": {
        "Aracaju": 2121, "Belém": 1778, "Belo Horizonte": 1372, "Boa Vista": 2107, "Brasília": 873,
        "Campo Grande": 559, "Cuiabá": 0, "Curitiba": 1302, "Florianópolis": 1543, "Fortaleza": 2329,
        "Goiânia": 740, "João Pessoa": 2495, "Macapá": 1822, "Maceió": 2302, "Manaus": 1453, "Natal": 2524,
        "Palmas": 1029, "Porto Alegre": 1679, "Porto Velho": 1137, "Recife": 2452, "Rio Branco": 1414,
        "Rio de Janeiro": 1575, "Salvador": 1915, "São Luís": 1942, "São Paulo": 1326, "Teresina": 1862,
        "Vitória": 1745
    },
    "Curitiba": {
        "Aracaju": 2061, "Belém": 2665, "Belo Horizonte": 820, "Boa Vista": 3370, "Brasília": 1081,
        "Campo Grande": 780, "Cuiabá": 1302, "Curitiba": 0, "Florianópolis": 251, "Fortaleza": 2670,
        "Goiânia": 972, "João Pessoa": 2545, "Macapá": 2836, "Maceió": 2259, "Manaus": 2734, "Natal": 2645,
        "Palmas": 1693, "Porto Alegre": 546, "Porto Velho": 2412, "Recife": 2459, "Rio Branco": 2601,
        "Rio de Janeiro": 675, "Salvador": 1784, "São Luís": 2599, "São Paulo": 338, "Teresina": 2362,
        "Vitória": 1076
    },
    "Florianópolis": {
        "Aracaju": 2207, "Belém": 2904, "Belo Horizonte": 973, "Boa Vista": 3620, "Brasília": 1314,
        "Campo Grande": 1007, "Cuiabá": 1543, "Curitiba": 251, "Florianópolis": 0, "Fortaleza": 2857,
        "Goiânia": 1215, "João Pessoa": 2693, "Macapá": 3082, "Maceió": 2402, "Manaus": 2981, "Natal": 2802,
        "Palmas": 1931, "Porto Alegre": 376, "Porto Velho": 2641, "Recife": 2603, "Rio Branco": 2809,
        "Rio de Janeiro": 748, "Salvador": 1930, "São Luís": 2821, "São Paulo": 489, "Teresina": 2573,
        "Vitória": 1160
    },
    "Fortaleza": {
        "Aracaju": 815, "Belém": 1133, "Belo Horizonte": 1893, "Boa Vista": 2562, "Brasília": 1687,
        "Campo Grande": 2547, "Cuiabá": 2329, "Curitiba": 2670, "Florianópolis": 2857, "Fortaleza": 0,
        "Goiânia": 1854, "João Pessoa": 555, "Macapá": 1451, "Maceió": 730, "Manaus": 2383, "Natal": 435,
        "Palmas": 1300, "Porto Alegre": 3213, "Porto Velho": 2855, "Recife": 629, "Rio Branco": 3300,
        "Rio de Janeiro": 2190, "Salvador": 1028, "São Luís": 652, "São Paulo": 2368, "Teresina": 495,
        "Vitória": 1855
    },
    "Goiânia": {
        "Aracaju": 1461, "Belém": 1693, "Belo Horizonte": 666, "Boa Vista": 2503, "Brasília": 173,
        "Campo Grande": 705, "Cuiabá": 740, "Curitiba": 972, "Florianópolis": 1215, "Fortaleza": 1854,
        "Goiânia": 0, "João Pessoa": 1889, "Macapá": 1868, "Maceió": 1656, "Manaus": 1912, "Natal": 1948,
        "Palmas": 724, "Porto Alegre": 1497, "Porto Velho": 1813, "Recife": 1829, "Rio Branco": 2138,
        "Rio de Janeiro": 936, "Salvador": 1225, "São Luís": 1662, "São Paulo": 810, "Teresina": 1467,
        "Vitória": 1022
    },
    "João Pessoa": {
        "Aracaju": 486, "Belém": 1636, "Belo Horizonte": 1726, "Boa Vista": 3067, "Brasília": 1716,
        "Campo Grande": 2593, "Cuiabá": 2495, "Curitiba": 2545, "Florianópolis": 2693, "Fortaleza": 688,
        "Goiânia": 1889, "João Pessoa": 0, "Macapá": 1964, "Maceió": 299, "Manaus": 2819, "Natal": 151,
        "Palmas": 1521, "Porto Alegre": 3066, "Porto Velho": 3200, "Recife": 104, "Rio Branco": 3632,
        "Rio de Janeiro": 1968, "Salvador": 763, "São Luís": 1162, "São Paulo": 2216, "Teresina": 905,
        "Vitória": 1581
    },
    "Macapá": {
        "Aracaju": 1967, "Belém": 329, "Belo Horizonte": 2349, "Boa Vista": 1110, "Brasília": 1791,
        "Campo Grande": 2309, "Cuiabá": 1822, "Curitiba": 2836, "Florianópolis": 3082, "Fortaleza": 1451,
        "Goiânia": 1868, "João Pessoa": 1964, "Macapá": 0, "Maceió": 2009, "Manaus": 1054, "Natal": 1874,
        "Palmas": 1177, "Porto Alegre": 3341, "Porto Velho": 1724, "Recife": 2005, "Rio Branco": 2159,
        "Rio de Janeiro": 2687, "Salvador": 2000, "São Luís": 803, "São Paulo": 2664, "Teresina": 1079,
        "Vitória": 2545
    },
    "Maceió": {
        "Aracaju": 201, "Belém": 1680, "Belo Horizonte": 1439, "Boa Vista": 3089, "Brasília": 1485,
        "Campo Grande": 2352, "Cuiabá": 2302, "Curitiba": 2259, "Florianópolis": 2402, "Fortaleza": 730,
        "Goiânia": 1656, "João Pessoa": 299, "Macapá": 2009, "Maceió": 0, "Manaus": 2778, "Natal": 434,
        "Palmas": 1383, "Porto Alegre": 2775, "Porto Velho": 3090, "Recife": 202, "Rio Branco": 3510,
        "Rio de Janeiro": 1671, "Salvador": 475, "São Luís": 1234, "São Paulo": 1928, "Teresina": 929,
        "Vitória": 1282
    },
    "Manaus": {
        "Aracaju": 2673, "Belém": 1292, "Belo Horizonte": 2556, "Boa Vista": 661, "Brasília": 1932,
        "Campo Grande": 2013, "Cuiabá": 1453, "Curitiba": 2734, "Florianópolis": 2981, "Fortaleza": 2383,
        "Goiânia": 1912, "João Pessoa": 2819, "Macapá": 1054, "Maceió": 2778, "Manaus": 0, "Natal": 2765,
        "Palmas": 1509, "Porto Alegre": 3132, "Porto Velho": 761, "Recife": 2833, "Rio Branco": 1149,
        "Rio de Janeiro": 2849, "Salvador": 2605, "São Luís": 1746, "São Paulo": 2689, "Teresina": 1921,
        "Vitória": 2865
    },
    "Natal": {
        "Aracaju": 604, "Belém": 1550, "Belo Horizonte": 1831, "Boa Vista": 2983, "Brasília": 1775,
        "Campo Grande": 2654, "Cuiabá": 2524, "Curitiba": 2645, "Florianópolis": 2802, "Fortaleza": 537,
        "Goiânia": 1948, "João Pessoa": 151, "Macapá": 1874, "Maceió": 434, "Manaus": 2765, "Natal": 0,
        "Palmas": 1527, "Porto Alegre": 3172, "Porto Velho": 3179, "Recife": 253, "Rio Branco": 3616,
        "Rio de Janeiro": 2085, "Salvador": 875, "São Luís": 1071, "São Paulo": 2320, "Teresina": 843,
        "Vitória": 1706
    },
    "Palmas": {
        "Aracaju": 1235, "Belém": 973, "Belo Horizonte": 1178, "Boa Vista": 1988, "Brasília": 620,
        "Campo Grande": 1320, "Cuiabá": 1029, "Curitiba": 1693, "Florianópolis": 1931, "Fortaleza": 1300,
        "Goiânia": 874, "João Pessoa": 1521, "Macapá": 1177, "Maceió": 1383, "Manaus": 1509, "Natal": 1527,
        "Palmas": 0, "Porto Alegre": 2222, "Porto Velho": 1711, "Recife": 1498, "Rio Branco": 2127,
        "Rio de Janeiro": 1512, "Salvador": 1114, "São Luís": 964, "São Paulo": 1493, "Teresina": 835,
        "Vitória": 1413
    },
    "Porto Alegre": {
        "Aracaju": 2580, "Belém": 3188, "Belo Horizonte": 1341, "Boa Vista": 3785, "Brasília": 1619,
        "Campo Grande": 1119, "Cuiabá": 1679, "Curitiba": 546, "Florianópolis": 376, "Fortaleza": 3213,
        "Goiânia": 1497, "João Pessoa": 3066, "Macapá": 3341, "Maceió": 2775, "Manaus": 3132, "Natal": 3172,
        "Palmas": 2222, "Porto Alegre": 0, "Porto Velho": 2706, "Recife": 2977, "Rio Branco": 2814,
        "Rio de Janeiro": 1123, "Salvador": 2303, "São Luís": 3142, "São Paulo": 852, "Teresina": 2909,
        "Vitória": 1536
    },
    "Porto Velho": {
        "Aracaju": 2946, "Belém": 1886, "Belo Horizonte": 2477, "Boa Vista": 1335, "Brasília": 1900,
        "Campo Grande": 1634, "Cuiabá": 1137, "Curitiba": 2412, "Florianópolis": 2641, "Fortaleza": 2855,
        "Goiânia": 1813, "João Pessoa": 3200, "Macapá": 1724, "Maceió": 3090, "Manaus": 761, "Natal": 3179,
        "Palmas": 1711, "Porto Alegre": 2706, "Porto Velho": 0, "Recife": 3190, "Rio Branco": 449,
        "Rio de Janeiro": 2707, "Salvador": 2808, "São Luís": 2274, "São Paulo": 2463, "Teresina": 2362,
        "Vitória": 2835
    },
    "Recife": {
        "Aracaju": 398, "Belém": 1676, "Belo Horizonte": 1639, "Boa Vista": 3103, "Brasília": 1657,
        "Campo Grande": 2530, "Cuiabá": 2452, "Curitiba": 2459, "Florianópolis": 2603, "Fortaleza": 629,
        "Goiânia": 1829, "João Pessoa": 104, "Macapá": 2005, "Maceió": 202, "Manaus": 2833, "Natal": 253,
        "Palmas": 1498, "Porto Alegre": 2977, "Porto Velho": 3190, "Recife": 0, "Rio Branco": 3618,
        "Rio de Janeiro": 1874, "Salvador": 675, "São Luís": 1209, "São Paulo": 2128, "Teresina": 934,
        "Vitória": 1483
    },
    "Rio Branco": {
        "Aracaju": 3359, "Belém": 2333, "Belo Horizonte": 2786, "Boa Vista": 1626, "Brasília": 2246,
        "Campo Grande": 1827, "Cuiabá": 1414, "Curitiba": 2601, "Florianópolis": 2809, "Fortaleza": 3300,
        "Goiânia": 2138, "João Pessoa": 3632, "Macapá": 2159, "Maceió": 3510, "Manaus": 1149, "Natal": 3616,
        "Palmas": 2127, "Porto Alegre": 2814, "Porto Velho": 544, "Recife": 3618, "Rio Branco": 0,
        "Rio de Janeiro": 2982, "Salvador": 3206, "São Luís": 2726, "São Paulo": 2704, "Teresina": 2806,
        "Vitória": 3156
    },
    "Rio de Janeiro": {
        "Aracaju": 1482, "Belém": 2450, "Belo Horizonte": 339, "Boa Vista": 3428, "Brasília": 933,
        "Campo Grande": 1212, "Cuiabá": 1575, "Curitiba": 675, "Florianópolis": 748, "Fortaleza": 2190,
        "Goiânia": 936, "João Pessoa": 1968, "Macapá": 2687, "Maceió": 1671, "Manaus": 2849, "Natal": 2085,
        "Palmas": 1512, "Porto Alegre": 1123, "Porto Velho": 2707, "Recife": 1874, "Rio Branco": 2982,
        "Rio de Janeiro": 0, "Salvador": 1209, "São Luís": 2266, "São Paulo": 357, "Teresina": 1979,
        "Vitória": 412
    },
    "Salvador": {
        "Aracaju": 277, "Belém": 1687, "Belo Horizonte": 964, "Boa Vista": 3009, "Brasília": 1060,
        "Campo Grande": 1905, "Cuiabá": 1915, "Curitiba": 1784, "Florianópolis": 1930, "Fortaleza": 1028,
        "Goiânia": 1225, "João Pessoa": 763, "Macapá": 2000, "Maceió": 475, "Manaus": 2605, "Natal": 875,
        "Palmas": 1114, "Porto Alegre": 2303, "Porto Velho": 2808, "Recife": 675, "Rio Branco": 3206,
        "Rio de Janeiro": 1209, "Salvador": 0, "São Luís": 1323, "São Paulo": 1453, "Teresina": 994,
        "Vitória": 839
    },
    "São Luís": {
        "Aracaju": 1226, "Belém": 481, "Belo Horizonte": 1932, "Boa Vista": 1913, "Brasília": 1524,
        "Campo Grande": 2284, "Cuiabá": 1942, "Curitiba": 2599, "Florianópolis": 2821, "Fortaleza": 652,
        "Goiânia": 1662, "João Pessoa": 1162, "Macapá": 803, "Maceió": 1234, "Manaus": 1746, "Natal": 1071,
        "Palmas": 964, "Porto Alegre": 3142, "Porto Velho": 2274, "Recife": 1209, "Rio Branco": 2726,
        "Rio de Janeiro": 2266, "Salvador": 1323, "São Luís": 0, "São Paulo": 2348, "Teresina": 329,
        "Vitória": 2023
    },
    "São Paulo": {
        "Aracaju": 1731, "Belém": 2463, "Belo Horizonte": 489, "Boa Vista": 3300, "Brasília": 873,
        "Campo Grande": 894, "Cuiabá": 1326, "Curitiba": 338, "Florianópolis": 489, "Fortaleza": 2368,
        "Goiânia": 810, "João Pessoa": 2216, "Macapá": 2664, "Maceió": 1928, "Manaus": 2689, "Natal": 2320,
        "Palmas": 1493, "Porto Alegre": 852, "Porto Velho": 2463, "Recife": 2128, "Rio Branco": 2704,
        "Rio de Janeiro": 357, "Salvador": 1453, "São Luís": 2348, "São Paulo": 0, "Teresina": 2091,
        "Vitória": 741
    },
    "Teresina": {
        "Aracaju": 903, "Belém": 750, "Belo Horizonte": 1652, "Boa Vista": 2169, "Brasília": 1313,
        "Campo Grande": 2132, "Cuiabá": 1862, "Curitiba": 2362, "Florianópolis": 2573, "Fortaleza": 495,
        "Goiânia": 1467, "João Pessoa": 905, "Macapá": 1079, "Maceió": 929, "Manaus": 1921, "Natal": 843,
        "Palmas": 835, "Porto Alegre": 2909, "Porto Velho": 2362, "Recife": 934, "Rio Branco": 2806,
        "Rio de Janeiro": 1979, "Salvador": 994, "São Luís": 446, "São Paulo": 2792, "Teresina": 0,
        "Vitória": 1713
    },
    "Vitória": {
        "Aracaju": 1102, "Belém": 2275, "Belo Horizonte": 378, "Boa Vista": 3394, "Brasília": 947,
        "Campo Grande": 1490, "Cuiabá": 1745, "Curitiba": 1076, "Florianópolis": 1160, "Fortaleza": 1855,
        "Goiânia": 1022, "João Pessoa": 1581, "Macapá": 2545, "Maceió": 1282, "Manaus": 2865, "Natal": 1706,
        "Palmas": 1413, "Porto Alegre": 1536, "Porto Velho": 2835, "Recife": 1483, "Rio Branco": 3156,
        "Rio de Janeiro": 412, "Salvador": 839, "São Luís": 2023, "São Paulo": 741, "Teresina": 1713,
        "Vitória": 0
    }
}

def busca_em_profundidade(inicio, objetivo, capitais):
    if inicio not in capitais:
        print(f"A capital '{inicio}' não existe.")
        return

    visitados = set()
    caminho = []
    distancia_total = [0]

    def algoritmo_dfs(cidade):
        if cidade in visitados:
            return False
        visitados.add(cidade)
        caminho.append(cidade)
        if cidade == objetivo:
            return True
        for vizinho, dist in capitais[cidade].vizinhos.items():
            if vizinho not in visitados:
                distancia_total[0] += dist
                if algoritmo_dfs(vizinho):
                    return True
                distancia_total[0] -= dist
        caminho.pop()
        return False

    print(f"\n\n🔍 Iniciando usca em profundidade de {inicio} até {objetivo}...\n")
    if algoritmo_dfs(inicio):
        print("✅ Caminho encontrado por DFS:\n")
        print(" → ".join(caminho))
        print(f"🛣️  Distância total percorrida: {distancia_total[0]} km")
        print(f" Número de cidades visitadas:{len(visitados)}\n\n")

        
        plotar_grafo(caminho, capitais)
    else:
        print("❌ Caminho não encontrado.")

def busca_em_largura(inicio, objetivo, capitais):
    if inicio not in capitais:
        print(f"A capital '{inicio}' não existe.")
        return

    fila = deque()
    fila.append((inicio, [inicio], 0))
    visitados = set()

    print(f"\n\n🔍 Iniciando busca em largura de {inicio} até {objetivo}...\n")

    while fila:
        atual, caminho, distancia = fila.popleft()
        if atual == objetivo:
            print("✅ Caminho encontrado por BFS:\n")
            print(" → ".join(caminho))
            print(f"🛣️  Distância total percorrida: {distancia} km")
            print(f" Número de cidades visitadas: {len(visitados)}\n\n")
            plotar_grafo(caminho, capitais)
            return
        if atual not in visitados:
            visitados.add(atual)
            for vizinho, dist in capitais[atual].vizinhos.items():
                if vizinho not in visitados:
                    fila.append((vizinho, caminho + [vizinho], distancia + dist))

    print("❌ Caminho não encontrado.")

def busca_a_estrela(inicio, objetivo, capitais, heuristica):
    if inicio not in capitais:
        print(f"A capital '{inicio}' não existe.")
        return
    if objetivo not in capitais:
        print(f"A capital '{objetivo}' não existe.")
        return

    fronteira = []
    heapq.heappush(fronteira, (heuristica[inicio][objetivo], 0, inicio, [inicio]))
    
    menores_custos = {capital: float('inf') for capital in capitais}
    menores_custos[inicio] = 0
    visitados = set()  # Contador de nodos visitas

    print(f"\n\n🔍 Iniciando A* de {inicio} até {objetivo}...\n")

    while fronteira:
        _, custo_real, capital_atual, caminho = heapq.heappop(fronteira)
        visitados.add(capital_atual)  # Marca a cidade como visitada
        
        if capital_atual == objetivo:
            print("✅ Caminho encontrado por A*:\n")
            print(" → ".join(caminho))
            print(f"🛣️  Distância total rodoviária: {custo_real} km")
            print(f" Número de cidades visitadas: {len(visitados)}\n")
            plotar_grafo(caminho, capitais)
            return
        
        for vizinho, distancia_estrada in capitais[capital_atual].vizinhos.items():
            custo_acumulado = custo_real + distancia_estrada
            
            if custo_acumulado < menores_custos[vizinho]:
                menores_custos[vizinho] = custo_acumulado
                custo_estimado_total = custo_acumulado + heuristica[vizinho][objetivo]
                
                heapq.heappush(fronteira, (
                    custo_estimado_total,
                    custo_acumulado,
                    vizinho,
                    caminho + [vizinho]
                ))

    print("❌ Rota não encontrada.")

def plotar_grafo(caminho, capitais): # OPCIONAL
    G = nx.Graph()

    # Adiciona os nós e arestas
    for cidade, capital in capitais.items():
        for vizinho, dist in capital.vizinhos.items():
            if not G.has_edge(cidade, vizinho):  # evitar duplicações
                G.add_edge(cidade, vizinho, weight=dist)

    pos = nx.spring_layout(G, seed=69)  # layout dos nós

    nx.draw(G, pos, with_labels=True, node_size=300, font_size=8)
    labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=labels, font_size=6)

    # Destacar o caminho
    if caminho:
        edges = list(zip(caminho, caminho[1:]))
        nx.draw_networkx_edges(G, pos, edgelist=edges, edge_color='green', width=2)
        nx.draw_networkx_nodes(G, pos, nodelist=caminho, node_color='green')

    plt.title("Caminho percorrido")
    plt.show()

    
# Testes

busca_em_profundidade("Porto Velho", "Vitória", listaDeCapitais)
busca_em_largura("Porto Velho", "Vitória", listaDeCapitais) 
busca_a_estrela("Porto Velho", "Vitória", listaDeCapitais, heuristicas)

busca_em_profundidade("Curitiba", "Macapá", listaDeCapitais)
busca_em_largura("Curitiba", "Macapá", listaDeCapitais) 
busca_a_estrela("Curitiba", "Macapá", listaDeCapitais, heuristicas)
