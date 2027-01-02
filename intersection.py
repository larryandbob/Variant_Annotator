from gff_parser import gff_main
from vcf_parser import vcf_main
from pprint import pprint
import csv

gff_list = gff_main()
vcf_list = vcf_main()

def chrom(vcf, vcf_num):
    return vcf[vcf_num]["chrom"]

def pos(vcf, vcf_num):
    return vcf[vcf_num]["pos"]

def ref(vcf, vcf_num):
    return vcf[vcf_num]["ref"]

def alt(vcf, vcf_num):
    return "".join(vcf[vcf_num]["alt"])

def clinsig(vcf, vcf_num):
    return vcf[vcf_num]["info"]["CLNSIG"]


def join(vcf, vcf_num, gene, transcript, region):
    #Create an empty list
    #Have individual functions that find each of the things
    dic = {}
    dic["chrom"] = chrom(vcf, vcf_num)
    dic["pos"] = pos(vcf, vcf_num)
    dic["ref"] = ref(vcf, vcf_num)
    dic["alt"] = alt(vcf, vcf_num)
    try:
        dic["clinsig"] = clinsig(vcf, vcf_num)
    except KeyError:
        dic["clinsig"] = "Unknown"
    dic["gene"] = gene
    dic["transcript"] = transcript
    dic["region"] = region
    
    return dic

def main(vcf, gff):
    #Goes through the vcf file list and finds out the region for the variant
    list = []
    for vcf_dic in vcf:
        gene = None
        transcript = None
        region = None
        for gff_dic in gff:
            if gff_dic["start"] <= int(vcf_dic["pos"]) <= gff_dic["end"]:
                try:
                    if gff_dic["type"] == "gene":
                        try:
                            gene = gff_dic["attributes"]["Name"]
                        except KeyError:
                            gene = "Unknown"
                    elif gff_dic["type"] == "mRNA" and "Ensembl_canonical" in gff_dic["attributes"]["tag"]:
                        transcript = gff[gff.index(gff_dic)]["attributes"]["ID"]
                except KeyError:
                    pass
        for gffs in gff:
            if (gffs["type"] == "CDS" or 
                gffs["type"] =="five_prime_UTR" or 
                gffs["type"] =="three_prime_UTR") and (gffs["attributes"]["Parent"] == transcript) and (gffs["start"] <= int(vcf_dic["pos"]) <= gffs["end"]):
                region = gffs["type"]
        if region == None:
            if gene == None:
                region = "intergenic"
            else:
                region = "intron"
        vcf_num = vcf.index(vcf_dic)
        list.append(join(vcf, vcf_num, gene, transcript, region))
    return list

def table(vcf, gff):
    order = ["chrom", "pos", "alt", "ref", "gene", "transcript", "region", "clinsig"]
    with open("output.csv", "w", newline = "", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=order)
        writer.writeheader()
        writer.writerows(main(vcf,gff))
            
table(vcf_list, gff_list)
