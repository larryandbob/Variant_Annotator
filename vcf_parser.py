#Inports
import gzip as g
def parser():
    i = 0
    pdict = {}
    #File Opening
    with g.open("example.vcf.gz","rt") as f:
        for line in f:
            line = line[:len(line)-1]
            if line.startswith("#"):
                continue
            else:
                i += 1
                values = line.split('\t')
                pdict[i] = {"chrom": values[0],
                            "pos":values[1],
                            "id":values[2],
                            "ref":values[3],
                            "alt":values[4],
                            "qual":values[5],
                            "filter":"blank",
                            "info":"blank",
                            }
                #Gives filter a list worth of values
                filter_vals = values[6].split(";")
                pdict[i]["filter"] = filter_vals
                #Goes through the string for info and splits them
                info_dic = {}
                info_list = values[7].split(";")
                for k in info_list:
                    if "=" in k:
                        list_to_hold_variables_during_the_for_loop = []
                        for j in k.split("="):
                            list_to_hold_variables_during_the_for_loop.append(j)
                        info_dic[list_to_hold_variables_during_the_for_loop[0]]= list_to_hold_variables_during_the_for_loop[1]
                    else:
                        info_dic[k] = True
                #Replaces info's old value
                pdict[i]["info"] = info_dic
    return pdict

def printer(parsed):
    for l in range(len(parsed)):
        print(parsed[l + 1])

printer(parser())


