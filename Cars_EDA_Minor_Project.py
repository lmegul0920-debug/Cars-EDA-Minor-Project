"""
MINOR PROJECT: EXPLORATORY DATA ANALYSIS ON A CARS DATASET

Self-contained Python project. The public ggplot2 mpg dataset (234 rows)
is embedded below, so a separate dataset file is not required.

Install dependencies:
    pip install pandas numpy matplotlib

Run:
    python Cars_EDA_Minor_Project.py

The program prints dataset inspection, data-quality checks, descriptive
statistics and findings. It saves seven charts in "cars_eda_charts".
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from io import StringIO
from pathlib import Path

# 1. LOAD DATA
# Source: ggplot2 mpg dataset. Dataset details are cited in the PDF report.
DATA_CSV = r""""manufacturer","model","displ","year","cyl","trans","drv","cty","hwy","fl","class"
"audi","a4",1.8,1999,4,"auto(l5)","f",18,29,"p","compact"
"audi","a4",1.8,1999,4,"manual(m5)","f",21,29,"p","compact"
"audi","a4",2,2008,4,"manual(m6)","f",20,31,"p","compact"
"audi","a4",2,2008,4,"auto(av)","f",21,30,"p","compact"
"audi","a4",2.8,1999,6,"auto(l5)","f",16,26,"p","compact"
"audi","a4",2.8,1999,6,"manual(m5)","f",18,26,"p","compact"
"audi","a4",3.1,2008,6,"auto(av)","f",18,27,"p","compact"
"audi","a4 quattro",1.8,1999,4,"manual(m5)","4",18,26,"p","compact"
"audi","a4 quattro",1.8,1999,4,"auto(l5)","4",16,25,"p","compact"
"audi","a4 quattro",2,2008,4,"manual(m6)","4",20,28,"p","compact"
"audi","a4 quattro",2,2008,4,"auto(s6)","4",19,27,"p","compact"
"audi","a4 quattro",2.8,1999,6,"auto(l5)","4",15,25,"p","compact"
"audi","a4 quattro",2.8,1999,6,"manual(m5)","4",17,25,"p","compact"
"audi","a4 quattro",3.1,2008,6,"auto(s6)","4",17,25,"p","compact"
"audi","a4 quattro",3.1,2008,6,"manual(m6)","4",15,25,"p","compact"
"audi","a6 quattro",2.8,1999,6,"auto(l5)","4",15,24,"p","midsize"
"audi","a6 quattro",3.1,2008,6,"auto(s6)","4",17,25,"p","midsize"
"audi","a6 quattro",4.2,2008,8,"auto(s6)","4",16,23,"p","midsize"
"chevrolet","c1500 suburban 2wd",5.3,2008,8,"auto(l4)","r",14,20,"r","suv"
"chevrolet","c1500 suburban 2wd",5.3,2008,8,"auto(l4)","r",11,15,"e","suv"
"chevrolet","c1500 suburban 2wd",5.3,2008,8,"auto(l4)","r",14,20,"r","suv"
"chevrolet","c1500 suburban 2wd",5.7,1999,8,"auto(l4)","r",13,17,"r","suv"
"chevrolet","c1500 suburban 2wd",6,2008,8,"auto(l4)","r",12,17,"r","suv"
"chevrolet","corvette",5.7,1999,8,"manual(m6)","r",16,26,"p","2seater"
"chevrolet","corvette",5.7,1999,8,"auto(l4)","r",15,23,"p","2seater"
"chevrolet","corvette",6.2,2008,8,"manual(m6)","r",16,26,"p","2seater"
"chevrolet","corvette",6.2,2008,8,"auto(s6)","r",15,25,"p","2seater"
"chevrolet","corvette",7,2008,8,"manual(m6)","r",15,24,"p","2seater"
"chevrolet","k1500 tahoe 4wd",5.3,2008,8,"auto(l4)","4",14,19,"r","suv"
"chevrolet","k1500 tahoe 4wd",5.3,2008,8,"auto(l4)","4",11,14,"e","suv"
"chevrolet","k1500 tahoe 4wd",5.7,1999,8,"auto(l4)","4",11,15,"r","suv"
"chevrolet","k1500 tahoe 4wd",6.5,1999,8,"auto(l4)","4",14,17,"d","suv"
"chevrolet","malibu",2.4,1999,4,"auto(l4)","f",19,27,"r","midsize"
"chevrolet","malibu",2.4,2008,4,"auto(l4)","f",22,30,"r","midsize"
"chevrolet","malibu",3.1,1999,6,"auto(l4)","f",18,26,"r","midsize"
"chevrolet","malibu",3.5,2008,6,"auto(l4)","f",18,29,"r","midsize"
"chevrolet","malibu",3.6,2008,6,"auto(s6)","f",17,26,"r","midsize"
"dodge","caravan 2wd",2.4,1999,4,"auto(l3)","f",18,24,"r","minivan"
"dodge","caravan 2wd",3,1999,6,"auto(l4)","f",17,24,"r","minivan"
"dodge","caravan 2wd",3.3,1999,6,"auto(l4)","f",16,22,"r","minivan"
"dodge","caravan 2wd",3.3,1999,6,"auto(l4)","f",16,22,"r","minivan"
"dodge","caravan 2wd",3.3,2008,6,"auto(l4)","f",17,24,"r","minivan"
"dodge","caravan 2wd",3.3,2008,6,"auto(l4)","f",17,24,"r","minivan"
"dodge","caravan 2wd",3.3,2008,6,"auto(l4)","f",11,17,"e","minivan"
"dodge","caravan 2wd",3.8,1999,6,"auto(l4)","f",15,22,"r","minivan"
"dodge","caravan 2wd",3.8,1999,6,"auto(l4)","f",15,21,"r","minivan"
"dodge","caravan 2wd",3.8,2008,6,"auto(l6)","f",16,23,"r","minivan"
"dodge","caravan 2wd",4,2008,6,"auto(l6)","f",16,23,"r","minivan"
"dodge","dakota pickup 4wd",3.7,2008,6,"manual(m6)","4",15,19,"r","pickup"
"dodge","dakota pickup 4wd",3.7,2008,6,"auto(l4)","4",14,18,"r","pickup"
"dodge","dakota pickup 4wd",3.9,1999,6,"auto(l4)","4",13,17,"r","pickup"
"dodge","dakota pickup 4wd",3.9,1999,6,"manual(m5)","4",14,17,"r","pickup"
"dodge","dakota pickup 4wd",4.7,2008,8,"auto(l5)","4",14,19,"r","pickup"
"dodge","dakota pickup 4wd",4.7,2008,8,"auto(l5)","4",14,19,"r","pickup"
"dodge","dakota pickup 4wd",4.7,2008,8,"auto(l5)","4",9,12,"e","pickup"
"dodge","dakota pickup 4wd",5.2,1999,8,"manual(m5)","4",11,17,"r","pickup"
"dodge","dakota pickup 4wd",5.2,1999,8,"auto(l4)","4",11,15,"r","pickup"
"dodge","durango 4wd",3.9,1999,6,"auto(l4)","4",13,17,"r","suv"
"dodge","durango 4wd",4.7,2008,8,"auto(l5)","4",13,17,"r","suv"
"dodge","durango 4wd",4.7,2008,8,"auto(l5)","4",9,12,"e","suv"
"dodge","durango 4wd",4.7,2008,8,"auto(l5)","4",13,17,"r","suv"
"dodge","durango 4wd",5.2,1999,8,"auto(l4)","4",11,16,"r","suv"
"dodge","durango 4wd",5.7,2008,8,"auto(l5)","4",13,18,"r","suv"
"dodge","durango 4wd",5.9,1999,8,"auto(l4)","4",11,15,"r","suv"
"dodge","ram 1500 pickup 4wd",4.7,2008,8,"manual(m6)","4",12,16,"r","pickup"
"dodge","ram 1500 pickup 4wd",4.7,2008,8,"auto(l5)","4",9,12,"e","pickup"
"dodge","ram 1500 pickup 4wd",4.7,2008,8,"auto(l5)","4",13,17,"r","pickup"
"dodge","ram 1500 pickup 4wd",4.7,2008,8,"auto(l5)","4",13,17,"r","pickup"
"dodge","ram 1500 pickup 4wd",4.7,2008,8,"manual(m6)","4",12,16,"r","pickup"
"dodge","ram 1500 pickup 4wd",4.7,2008,8,"manual(m6)","4",9,12,"e","pickup"
"dodge","ram 1500 pickup 4wd",5.2,1999,8,"auto(l4)","4",11,15,"r","pickup"
"dodge","ram 1500 pickup 4wd",5.2,1999,8,"manual(m5)","4",11,16,"r","pickup"
"dodge","ram 1500 pickup 4wd",5.7,2008,8,"auto(l5)","4",13,17,"r","pickup"
"dodge","ram 1500 pickup 4wd",5.9,1999,8,"auto(l4)","4",11,15,"r","pickup"
"ford","expedition 2wd",4.6,1999,8,"auto(l4)","r",11,17,"r","suv"
"ford","expedition 2wd",5.4,1999,8,"auto(l4)","r",11,17,"r","suv"
"ford","expedition 2wd",5.4,2008,8,"auto(l6)","r",12,18,"r","suv"
"ford","explorer 4wd",4,1999,6,"auto(l5)","4",14,17,"r","suv"
"ford","explorer 4wd",4,1999,6,"manual(m5)","4",15,19,"r","suv"
"ford","explorer 4wd",4,1999,6,"auto(l5)","4",14,17,"r","suv"
"ford","explorer 4wd",4,2008,6,"auto(l5)","4",13,19,"r","suv"
"ford","explorer 4wd",4.6,2008,8,"auto(l6)","4",13,19,"r","suv"
"ford","explorer 4wd",5,1999,8,"auto(l4)","4",13,17,"r","suv"
"ford","f150 pickup 4wd",4.2,1999,6,"auto(l4)","4",14,17,"r","pickup"
"ford","f150 pickup 4wd",4.2,1999,6,"manual(m5)","4",14,17,"r","pickup"
"ford","f150 pickup 4wd",4.6,1999,8,"manual(m5)","4",13,16,"r","pickup"
"ford","f150 pickup 4wd",4.6,1999,8,"auto(l4)","4",13,16,"r","pickup"
"ford","f150 pickup 4wd",4.6,2008,8,"auto(l4)","4",13,17,"r","pickup"
"ford","f150 pickup 4wd",5.4,1999,8,"auto(l4)","4",11,15,"r","pickup"
"ford","f150 pickup 4wd",5.4,2008,8,"auto(l4)","4",13,17,"r","pickup"
"ford","mustang",3.8,1999,6,"manual(m5)","r",18,26,"r","subcompact"
"ford","mustang",3.8,1999,6,"auto(l4)","r",18,25,"r","subcompact"
"ford","mustang",4,2008,6,"manual(m5)","r",17,26,"r","subcompact"
"ford","mustang",4,2008,6,"auto(l5)","r",16,24,"r","subcompact"
"ford","mustang",4.6,1999,8,"auto(l4)","r",15,21,"r","subcompact"
"ford","mustang",4.6,1999,8,"manual(m5)","r",15,22,"r","subcompact"
"ford","mustang",4.6,2008,8,"manual(m5)","r",15,23,"r","subcompact"
"ford","mustang",4.6,2008,8,"auto(l5)","r",15,22,"r","subcompact"
"ford","mustang",5.4,2008,8,"manual(m6)","r",14,20,"p","subcompact"
"honda","civic",1.6,1999,4,"manual(m5)","f",28,33,"r","subcompact"
"honda","civic",1.6,1999,4,"auto(l4)","f",24,32,"r","subcompact"
"honda","civic",1.6,1999,4,"manual(m5)","f",25,32,"r","subcompact"
"honda","civic",1.6,1999,4,"manual(m5)","f",23,29,"p","subcompact"
"honda","civic",1.6,1999,4,"auto(l4)","f",24,32,"r","subcompact"
"honda","civic",1.8,2008,4,"manual(m5)","f",26,34,"r","subcompact"
"honda","civic",1.8,2008,4,"auto(l5)","f",25,36,"r","subcompact"
"honda","civic",1.8,2008,4,"auto(l5)","f",24,36,"c","subcompact"
"honda","civic",2,2008,4,"manual(m6)","f",21,29,"p","subcompact"
"hyundai","sonata",2.4,1999,4,"auto(l4)","f",18,26,"r","midsize"
"hyundai","sonata",2.4,1999,4,"manual(m5)","f",18,27,"r","midsize"
"hyundai","sonata",2.4,2008,4,"auto(l4)","f",21,30,"r","midsize"
"hyundai","sonata",2.4,2008,4,"manual(m5)","f",21,31,"r","midsize"
"hyundai","sonata",2.5,1999,6,"auto(l4)","f",18,26,"r","midsize"
"hyundai","sonata",2.5,1999,6,"manual(m5)","f",18,26,"r","midsize"
"hyundai","sonata",3.3,2008,6,"auto(l5)","f",19,28,"r","midsize"
"hyundai","tiburon",2,1999,4,"auto(l4)","f",19,26,"r","subcompact"
"hyundai","tiburon",2,1999,4,"manual(m5)","f",19,29,"r","subcompact"
"hyundai","tiburon",2,2008,4,"manual(m5)","f",20,28,"r","subcompact"
"hyundai","tiburon",2,2008,4,"auto(l4)","f",20,27,"r","subcompact"
"hyundai","tiburon",2.7,2008,6,"auto(l4)","f",17,24,"r","subcompact"
"hyundai","tiburon",2.7,2008,6,"manual(m6)","f",16,24,"r","subcompact"
"hyundai","tiburon",2.7,2008,6,"manual(m5)","f",17,24,"r","subcompact"
"jeep","grand cherokee 4wd",3,2008,6,"auto(l5)","4",17,22,"d","suv"
"jeep","grand cherokee 4wd",3.7,2008,6,"auto(l5)","4",15,19,"r","suv"
"jeep","grand cherokee 4wd",4,1999,6,"auto(l4)","4",15,20,"r","suv"
"jeep","grand cherokee 4wd",4.7,1999,8,"auto(l4)","4",14,17,"r","suv"
"jeep","grand cherokee 4wd",4.7,2008,8,"auto(l5)","4",9,12,"e","suv"
"jeep","grand cherokee 4wd",4.7,2008,8,"auto(l5)","4",14,19,"r","suv"
"jeep","grand cherokee 4wd",5.7,2008,8,"auto(l5)","4",13,18,"r","suv"
"jeep","grand cherokee 4wd",6.1,2008,8,"auto(l5)","4",11,14,"p","suv"
"land rover","range rover",4,1999,8,"auto(l4)","4",11,15,"p","suv"
"land rover","range rover",4.2,2008,8,"auto(s6)","4",12,18,"r","suv"
"land rover","range rover",4.4,2008,8,"auto(s6)","4",12,18,"r","suv"
"land rover","range rover",4.6,1999,8,"auto(l4)","4",11,15,"p","suv"
"lincoln","navigator 2wd",5.4,1999,8,"auto(l4)","r",11,17,"r","suv"
"lincoln","navigator 2wd",5.4,1999,8,"auto(l4)","r",11,16,"p","suv"
"lincoln","navigator 2wd",5.4,2008,8,"auto(l6)","r",12,18,"r","suv"
"mercury","mountaineer 4wd",4,1999,6,"auto(l5)","4",14,17,"r","suv"
"mercury","mountaineer 4wd",4,2008,6,"auto(l5)","4",13,19,"r","suv"
"mercury","mountaineer 4wd",4.6,2008,8,"auto(l6)","4",13,19,"r","suv"
"mercury","mountaineer 4wd",5,1999,8,"auto(l4)","4",13,17,"r","suv"
"nissan","altima",2.4,1999,4,"manual(m5)","f",21,29,"r","compact"
"nissan","altima",2.4,1999,4,"auto(l4)","f",19,27,"r","compact"
"nissan","altima",2.5,2008,4,"auto(av)","f",23,31,"r","midsize"
"nissan","altima",2.5,2008,4,"manual(m6)","f",23,32,"r","midsize"
"nissan","altima",3.5,2008,6,"manual(m6)","f",19,27,"p","midsize"
"nissan","altima",3.5,2008,6,"auto(av)","f",19,26,"p","midsize"
"nissan","maxima",3,1999,6,"auto(l4)","f",18,26,"r","midsize"
"nissan","maxima",3,1999,6,"manual(m5)","f",19,25,"r","midsize"
"nissan","maxima",3.5,2008,6,"auto(av)","f",19,25,"p","midsize"
"nissan","pathfinder 4wd",3.3,1999,6,"auto(l4)","4",14,17,"r","suv"
"nissan","pathfinder 4wd",3.3,1999,6,"manual(m5)","4",15,17,"r","suv"
"nissan","pathfinder 4wd",4,2008,6,"auto(l5)","4",14,20,"p","suv"
"nissan","pathfinder 4wd",5.6,2008,8,"auto(s5)","4",12,18,"p","suv"
"pontiac","grand prix",3.1,1999,6,"auto(l4)","f",18,26,"r","midsize"
"pontiac","grand prix",3.8,1999,6,"auto(l4)","f",16,26,"p","midsize"
"pontiac","grand prix",3.8,1999,6,"auto(l4)","f",17,27,"r","midsize"
"pontiac","grand prix",3.8,2008,6,"auto(l4)","f",18,28,"r","midsize"
"pontiac","grand prix",5.3,2008,8,"auto(s4)","f",16,25,"p","midsize"
"subaru","forester awd",2.5,1999,4,"manual(m5)","4",18,25,"r","suv"
"subaru","forester awd",2.5,1999,4,"auto(l4)","4",18,24,"r","suv"
"subaru","forester awd",2.5,2008,4,"manual(m5)","4",20,27,"r","suv"
"subaru","forester awd",2.5,2008,4,"manual(m5)","4",19,25,"p","suv"
"subaru","forester awd",2.5,2008,4,"auto(l4)","4",20,26,"r","suv"
"subaru","forester awd",2.5,2008,4,"auto(l4)","4",18,23,"p","suv"
"subaru","impreza awd",2.2,1999,4,"auto(l4)","4",21,26,"r","subcompact"
"subaru","impreza awd",2.2,1999,4,"manual(m5)","4",19,26,"r","subcompact"
"subaru","impreza awd",2.5,1999,4,"manual(m5)","4",19,26,"r","subcompact"
"subaru","impreza awd",2.5,1999,4,"auto(l4)","4",19,26,"r","subcompact"
"subaru","impreza awd",2.5,2008,4,"auto(s4)","4",20,25,"p","compact"
"subaru","impreza awd",2.5,2008,4,"auto(s4)","4",20,27,"r","compact"
"subaru","impreza awd",2.5,2008,4,"manual(m5)","4",19,25,"p","compact"
"subaru","impreza awd",2.5,2008,4,"manual(m5)","4",20,27,"r","compact"
"toyota","4runner 4wd",2.7,1999,4,"manual(m5)","4",15,20,"r","suv"
"toyota","4runner 4wd",2.7,1999,4,"auto(l4)","4",16,20,"r","suv"
"toyota","4runner 4wd",3.4,1999,6,"auto(l4)","4",15,19,"r","suv"
"toyota","4runner 4wd",3.4,1999,6,"manual(m5)","4",15,17,"r","suv"
"toyota","4runner 4wd",4,2008,6,"auto(l5)","4",16,20,"r","suv"
"toyota","4runner 4wd",4.7,2008,8,"auto(l5)","4",14,17,"r","suv"
"toyota","camry",2.2,1999,4,"manual(m5)","f",21,29,"r","midsize"
"toyota","camry",2.2,1999,4,"auto(l4)","f",21,27,"r","midsize"
"toyota","camry",2.4,2008,4,"manual(m5)","f",21,31,"r","midsize"
"toyota","camry",2.4,2008,4,"auto(l5)","f",21,31,"r","midsize"
"toyota","camry",3,1999,6,"auto(l4)","f",18,26,"r","midsize"
"toyota","camry",3,1999,6,"manual(m5)","f",18,26,"r","midsize"
"toyota","camry",3.5,2008,6,"auto(s6)","f",19,28,"r","midsize"
"toyota","camry solara",2.2,1999,4,"auto(l4)","f",21,27,"r","compact"
"toyota","camry solara",2.2,1999,4,"manual(m5)","f",21,29,"r","compact"
"toyota","camry solara",2.4,2008,4,"manual(m5)","f",21,31,"r","compact"
"toyota","camry solara",2.4,2008,4,"auto(s5)","f",22,31,"r","compact"
"toyota","camry solara",3,1999,6,"auto(l4)","f",18,26,"r","compact"
"toyota","camry solara",3,1999,6,"manual(m5)","f",18,26,"r","compact"
"toyota","camry solara",3.3,2008,6,"auto(s5)","f",18,27,"r","compact"
"toyota","corolla",1.8,1999,4,"auto(l3)","f",24,30,"r","compact"
"toyota","corolla",1.8,1999,4,"auto(l4)","f",24,33,"r","compact"
"toyota","corolla",1.8,1999,4,"manual(m5)","f",26,35,"r","compact"
"toyota","corolla",1.8,2008,4,"manual(m5)","f",28,37,"r","compact"
"toyota","corolla",1.8,2008,4,"auto(l4)","f",26,35,"r","compact"
"toyota","land cruiser wagon 4wd",4.7,1999,8,"auto(l4)","4",11,15,"r","suv"
"toyota","land cruiser wagon 4wd",5.7,2008,8,"auto(s6)","4",13,18,"r","suv"
"toyota","toyota tacoma 4wd",2.7,1999,4,"manual(m5)","4",15,20,"r","pickup"
"toyota","toyota tacoma 4wd",2.7,1999,4,"auto(l4)","4",16,20,"r","pickup"
"toyota","toyota tacoma 4wd",2.7,2008,4,"manual(m5)","4",17,22,"r","pickup"
"toyota","toyota tacoma 4wd",3.4,1999,6,"manual(m5)","4",15,17,"r","pickup"
"toyota","toyota tacoma 4wd",3.4,1999,6,"auto(l4)","4",15,19,"r","pickup"
"toyota","toyota tacoma 4wd",4,2008,6,"manual(m6)","4",15,18,"r","pickup"
"toyota","toyota tacoma 4wd",4,2008,6,"auto(l5)","4",16,20,"r","pickup"
"volkswagen","gti",2,1999,4,"manual(m5)","f",21,29,"r","compact"
"volkswagen","gti",2,1999,4,"auto(l4)","f",19,26,"r","compact"
"volkswagen","gti",2,2008,4,"manual(m6)","f",21,29,"p","compact"
"volkswagen","gti",2,2008,4,"auto(s6)","f",22,29,"p","compact"
"volkswagen","gti",2.8,1999,6,"manual(m5)","f",17,24,"r","compact"
"volkswagen","jetta",1.9,1999,4,"manual(m5)","f",33,44,"d","compact"
"volkswagen","jetta",2,1999,4,"manual(m5)","f",21,29,"r","compact"
"volkswagen","jetta",2,1999,4,"auto(l4)","f",19,26,"r","compact"
"volkswagen","jetta",2,2008,4,"auto(s6)","f",22,29,"p","compact"
"volkswagen","jetta",2,2008,4,"manual(m6)","f",21,29,"p","compact"
"volkswagen","jetta",2.5,2008,5,"auto(s6)","f",21,29,"r","compact"
"volkswagen","jetta",2.5,2008,5,"manual(m5)","f",21,29,"r","compact"
"volkswagen","jetta",2.8,1999,6,"auto(l4)","f",16,23,"r","compact"
"volkswagen","jetta",2.8,1999,6,"manual(m5)","f",17,24,"r","compact"
"volkswagen","new beetle",1.9,1999,4,"manual(m5)","f",35,44,"d","subcompact"
"volkswagen","new beetle",1.9,1999,4,"auto(l4)","f",29,41,"d","subcompact"
"volkswagen","new beetle",2,1999,4,"manual(m5)","f",21,29,"r","subcompact"
"volkswagen","new beetle",2,1999,4,"auto(l4)","f",19,26,"r","subcompact"
"volkswagen","new beetle",2.5,2008,5,"manual(m5)","f",20,28,"r","subcompact"
"volkswagen","new beetle",2.5,2008,5,"auto(s6)","f",20,29,"r","subcompact"
"volkswagen","passat",1.8,1999,4,"manual(m5)","f",21,29,"p","midsize"
"volkswagen","passat",1.8,1999,4,"auto(l5)","f",18,29,"p","midsize"
"volkswagen","passat",2,2008,4,"auto(s6)","f",19,28,"p","midsize"
"volkswagen","passat",2,2008,4,"manual(m6)","f",21,29,"p","midsize"
"volkswagen","passat",2.8,1999,6,"auto(l5)","f",16,26,"p","midsize"
"volkswagen","passat",2.8,1999,6,"manual(m5)","f",18,26,"p","midsize"
"volkswagen","passat",3.6,2008,6,"auto(s6)","f",17,26,"p","midsize"
"""

df_raw = pd.read_csv(StringIO(DATA_CSV))
print("\n========== DATASET OVERVIEW ==========")
print("Original shape:", df_raw.shape)
print("\nFirst five rows:")
print(df_raw.head())
print("\nColumn names:", df_raw.columns.tolist())
print("\nData types:")
print(df_raw.dtypes)
print("\nNumerical columns:", df_raw.select_dtypes(include=np.number).columns.tolist())
print("Categorical columns:", df_raw.select_dtypes(exclude=np.number).columns.tolist())

# 2. DATA QUALITY CHECKS
print("\n========== DATA QUALITY CHECKS ==========")
print("Missing values by column:")
print(df_raw.isnull().sum())
print("Total missing values:", int(df_raw.isnull().sum().sum()))
print("Exact duplicate rows:", int(df_raw.duplicated().sum()))

# 3. DATA CLEANING
df = df_raw.copy()
for column in df.select_dtypes(include="object").columns:
    df[column] = df[column].astype(str).str.strip()

# Remove only exact duplicate rows.
df = df.drop_duplicates().copy()

# Group detailed transmission labels into Automatic and Manual.
df["transmission_type"] = np.where(
    df["trans"].str.startswith("auto"), "Automatic", "Manual"
)

print("\n========== CLEANING SUMMARY ==========")
print("Rows before cleaning:", len(df_raw))
print("Rows after cleaning:", len(df))
print("Duplicate rows removed:", len(df_raw) - len(df))
print("Missing values after cleaning:", int(df.isnull().sum().sum()))

# 4. DESCRIPTIVE STATISTICS
print("\n========== NUMERICAL SUMMARY ==========")
print(df.describe().round(2))
print("\n========== CATEGORICAL SUMMARY ==========")
for column in df.select_dtypes(exclude=np.number).columns:
    print("\n", column)
    print(df[column].value_counts())

# 5. OUTLIER SCREENING WITH THE IQR METHOD
print("\n========== OUTLIER CHECK ==========")
for column in ["cty", "hwy", "displ"]:
    q1 = df[column].quantile(0.25)
    q3 = df[column].quantile(0.75)
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr
    count = int(((df[column] < lower) | (df[column] > upper)).sum())
    print(f"{column}: {count} IQR-flagged records (bounds {lower:.2f} to {upper:.2f})")

# 6. VISUAL EXPLORATORY DATA ANALYSIS
output_dir = Path(__file__).resolve().parent / "cars_eda_charts"
output_dir.mkdir(exist_ok=True)

def save_chart(filename):
    """Save the current chart as a PNG image."""
    plt.tight_layout()
    plt.savefig(output_dir / filename, dpi=180, bbox_inches="tight")
    plt.close()

# Chart 1: Distribution of cars by vehicle class.
plt.figure(figsize=(9, 5))
counts = df["class"].value_counts()
plt.bar(counts.index, counts.values)
plt.title("Distribution of Cars by Vehicle Class")
plt.xlabel("Vehicle class")
plt.ylabel("Number of records")
plt.xticks(rotation=25, ha="right")
save_chart("01_vehicle_class_distribution.png")

# Chart 2: Distribution of highway fuel economy.
plt.figure(figsize=(9, 5))
plt.hist(df["hwy"], bins=14, edgecolor="black")
plt.title("Distribution of Highway Fuel Economy")
plt.xlabel("Highway fuel economy (miles per gallon)")
plt.ylabel("Number of records")
save_chart("02_highway_mpg_histogram.png")

# Chart 3: City fuel economy by vehicle class.
plt.figure(figsize=(9, 5))
class_order = df.groupby("class")["cty"].median().sort_values(ascending=False).index.tolist()
box_data = [df.loc[df["class"] == name, "cty"].values for name in class_order]
plt.boxplot(box_data, tick_labels=class_order)
plt.title("City Fuel Economy by Vehicle Class")
plt.xlabel("Vehicle class")
plt.ylabel("City fuel economy (miles per gallon)")
plt.xticks(rotation=25, ha="right")
save_chart("03_city_mpg_by_class.png")

# Chart 4: Engine displacement vs highway fuel economy.
plt.figure(figsize=(9, 5))
plt.scatter(df["displ"], df["hwy"], alpha=0.75)
plt.title("Engine Displacement vs Highway Fuel Economy")
plt.xlabel("Engine displacement (litres)")
plt.ylabel("Highway fuel economy (miles per gallon)")
save_chart("04_engine_vs_highway_mpg.png")

# Chart 5: Highway fuel economy by number of cylinders.
plt.figure(figsize=(9, 5))
cylinder_values = sorted(df["cyl"].unique())
box_data = [df.loc[df["cyl"] == value, "hwy"].values for value in cylinder_values]
plt.boxplot(box_data, tick_labels=[str(value) for value in cylinder_values])
plt.title("Highway Fuel Economy by Number of Cylinders")
plt.xlabel("Number of cylinders")
plt.ylabel("Highway fuel economy (miles per gallon)")
save_chart("05_highway_mpg_by_cylinders.png")

# Chart 6: Correlation heatmap.
plt.figure(figsize=(7, 5))
correlation = df[["displ", "cyl", "cty", "hwy"]].corr()
plt.imshow(correlation, aspect="auto")
plt.colorbar(label="Correlation coefficient")
plt.xticks(range(len(correlation.columns)), correlation.columns)
plt.yticks(range(len(correlation.index)), correlation.index)
for row in range(len(correlation.index)):
    for col in range(len(correlation.columns)):
        plt.text(col, row, f"{correlation.iloc[row, col]:.2f}",
                 ha="center", va="center")
plt.title("Correlation Between Selected Numerical Variables")
save_chart("06_correlation_heatmap.png")

# Chart 7: Average city and highway MPG by transmission type.
transmission_average = df.groupby("transmission_type")[["cty", "hwy"]].mean()
transmission_average = transmission_average.reindex(["Automatic", "Manual"])
plt.figure(figsize=(8, 5))
positions = np.arange(len(transmission_average.index))
bar_width = 0.35
plt.bar(positions - bar_width/2, transmission_average["cty"],
        bar_width, label="City MPG")
plt.bar(positions + bar_width/2, transmission_average["hwy"],
        bar_width, label="Highway MPG")
plt.title("Average Fuel Economy by Transmission Type")
plt.xlabel("Transmission type")
plt.ylabel("Average fuel economy (miles per gallon)")
plt.xticks(positions, transmission_average.index)
plt.legend()
save_chart("07_transmission_fuel_economy.png")

# 7. KEY FINDINGS
print("\n========== KEY FINDINGS ==========")
print("Most common vehicle class:", df["class"].value_counts().idxmax())
print("\nAverage highway MPG by class:")
print(df.groupby("class")["hwy"].mean().sort_values(ascending=False).round(2))
print("\nAverage highway MPG by cylinder count:")
print(df.groupby("cyl")["hwy"].mean().round(2))
print("\nAverage city and highway MPG by transmission:")
print(df.groupby("transmission_type")[["cty", "hwy"]].mean().round(2))
print("\nCorrelation: engine displacement vs highway MPG:",
      round(df["displ"].corr(df["hwy"]), 2))
print("Correlation: city MPG vs highway MPG:",
      round(df["cty"].corr(df["hwy"]), 2))

print("\nCharts saved in:", output_dir)
print("Project completed. This is EDA only; no machine-learning model is used.")
