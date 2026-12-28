import gzip as g
from pprint import pprint

def info(info_list, info_dic):
    for k in info_list:
        if "=" in k:
            list_to_hold_variables_during_the_for_loop = []
            for j in k.split("="):
                list_to_hold_variables_during_the_for_loop.append(j)
            info_dic[list_to_hold_variables_during_the_for_loop[0]]= list_to_hold_variables_during_the_for_loop[1]
        else:
            info_dic[k] = True

def parser():
    pdict = []
    #File Opening
    with g.open("example.vcf.gz","rt") as f:
        for line in f:
            line = line[:len(line)-1]
            if line.startswith("#"):
                continue
            else:
                info_dic = {}
                values = line.split('\t')
                filter_vals = values[6].split(";")
                if values[6] == ".":
                    filter_vals = []
                pdict.append({"chrom": values[0],
                            "pos":int(values[1]),
                            "id":values[2],
                            "ref":values[3],
                            "alt":values[4].split(","),
                            "qual":values[5],
                            "filter":filter_vals,
                            "info":info_dic,
                            })
                info_list = values[7].split(";")
                info(info_list, info_dic)
    return pdict

pprint(parser(), width = 1)

