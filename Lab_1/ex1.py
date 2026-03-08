import sys

def calc_comp_score(elems):
    scores = elems[3:8]
    scores.sort()
    final_score = float(scores[1]) + float(scores[2]) + float(scores[3])
    return final_score

def top_3(lines):
    sorted_list = []
    for line in lines:
        elems = line.split(" ")
        name = elems[0] + " " + elems[1]
        score = calc_comp_score(elems)
        sorted_list.append((name, score))
    sorted_list.sort(key = lambda x : x[1], reverse=True)

    print("final ranking:")
    for i in range(0, 3):
        print(f'{i+1}: {sorted_list[i][0]} - Score: {sorted_list[i][1]}')

def best_country(lines):
    print("Best Country:")
    countries_dict = {}
    for line in lines:
        elems = line.split(" ")
        country = elems[2]
        score = calc_comp_score(elems)
        if country in countries_dict.keys():
            countries_dict[country] += score
        else:
            countries_dict[country] = score
    countries_list = list(countries_dict.items())
    countries_list.sort(key = lambda x : x[1], reverse=True)
    print(f'{countries_list[0][0]} - Total score: {countries_list[0][1]}')

f1 = open("ex1_data.txt", "r+")
file_content = f1.read()
lines = file_content.split("\n")
lines = lines[0:len(lines)-1] # trim last element
top_3(lines)
print()
best_country(lines)
f1.close()

