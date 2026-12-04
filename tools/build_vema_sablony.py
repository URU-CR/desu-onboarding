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

# Nabídka oborů pro našeptávač v dotazníku = číselník oborů vzdělání zaslaný Vemou (xls, sloupce Kód / Název).
# Ověřování kódů používá úplnější seznam z šablony Vzdělání (obory_vzdelani, včetně skupinových kódů).
#   pip install xlrd; python3 tools/build_vema_sablony.py <šablona> <json> <obory.xls>
if len(sys.argv) > 3:
    import xlrd
    ws = xlrd.open_workbook(sys.argv[3]).sheet_by_index(0)
    cis['obory_nabidka'] = [[str(int(ws.cell_value(i, 0))), ws.cell_value(i, 1).strip()] for i in range(1, ws.nrows)]
    json.dump(cis, open(dst, 'w'), ensure_ascii=False, separators=(',', ':'))
    print('obory_nabidka:', len(cis['obory_nabidka']))
