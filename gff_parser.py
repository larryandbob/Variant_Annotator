import gzip as gz
from pprint import pprint


def check(type):
    types = ["gene","mRNA","CDS","exon","five_prime_UTR","three_prime_UTR"]
    if type in types:
        return True
    else: 
        return False
    
def main():
    gd = {}
    i = 0
    with gz.open("example.gff3.gz","rt") as f:
        for line in f:
            if line.startswith("#"):
                continue
            data = line.split("\t")
            data[-1] = data[-1][:-1]
            if check(data[2]):
                gd[i] = {"chrom":data[0],
                        "type":data[2],
                        "start":int(data[3]),
                        "end":int(data[4]),
                        "strand":data[6],
                        "attributes":"blank"}
                attributes = data[8].split(";")
                kv_dict = {}
                for keyval in attributes:
                    if "=" in keyval:
                        kv = keyval.split("=")
                        kv_dict[kv[0]] = kv[1]
                    else:
                        kv_dict[kv] = True
                gd[i]["attributes"] = kv_dict        
                i += 1
    return gd


pprint(main(), indent=4, width=1, sort_dicts=False)