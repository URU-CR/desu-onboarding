#!/usr/bin/env python3
"""Doplní data/vema_ciselniky.json o číselník oborů vzdělání (tobvz) z šablony Vzdělání od Vemy (je novější a úplnější než ten v ZHLAV).
Šablony satelitních tabulek (data/sablony/*.xlsx) se do aplikace jen zkopírují – export do nich zapisuje data (viz DocGen.buildVemaSatellite).
Použití: python3 tools/build_vema_sablony.py data/sablony/Vzdelani.xlsx [data/vema_ciselniky.json]"""
import sys, json, openpyxl
src = sys.argv[1]; dst = sys.argv[2] if len(sys.argv) > 2 else 'data/vema_ciselniky.json'
wb = openpyxl.load_workbook(src, read_only=True)
rows = [[str(r[1]), '' if r[2] is None else str(r[2])] for r in wb['Číselníky'].iter_rows(min_row=2, values_only=True) if r[0] == 'tobvz']
cis = json.load(open(dst))
cis['obory_vzdelani'] = rows
json.dump(cis, open(dst, 'w'), ensure_ascii=False, separators=(',', ':'))
print('obory_vzdelani:', len(rows))
