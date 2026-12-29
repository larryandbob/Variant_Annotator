import gzip as gz
from pprint import pprint


def check(type):
    types = ["gene","mRNA","CDS","exon","five_prime_UTR","three_prime_UTR"]
    if type in types:
        return True
    else: 
        return False
    
def gff_main():
    gd = []
    with gz.open("example.gff3.gz","rt") as f:
        for line in f:
            kv_dict = {}
            if line.startswith("#"):
                continue
            data = line.split("\t")
            data[-1] = data[-1][:-1]
            if check(data[2]):
                gd.append({"chrom":data[0],
                        "type":data[2],
                        "start":int(data[3]),
                        "end":int(data[4]),
                        "strand":data[6],
                        "attributes":kv_dict})
                attributes = data[8].split(";")
                for keyval in attributes:
                    if "=" in keyval:
                        kv = keyval.split("=")
                        kv_dict[kv[0]] = kv[1]
                    else:
                        kv_dict[kv] = True       
    return gd



#pprint(gff_main(), indent=4, width=1, sort_dicts=False)
