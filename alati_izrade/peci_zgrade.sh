#!/bin/bash
# Ispeci svjetlo za zgrade i stanove, jedno po jedno.   bash alati_izrade/peci_zgrade.sh ["paket soba soba" ...]
cd "$(dirname "$0")/.."; [ $# = 0 ] && set -- "zgrada_a ulaz_a sprat_a sprat_a_st" "zgrada_b ulaz_b sprat_b sprat_b_st" "zgrada_c ulaz_c sprat_c sprat_c_st" "stan_g1 g1_soba g1_kuh g1_kup"
for p in "$@"; do s=${p#* }; timeout 1500 alati/venv/bin/python alati_izrade/svjetlo.py peci 96 $s 2>&1 | grep --line-buffered -E "^peceno|^cisto|Error|Traceback"; done
