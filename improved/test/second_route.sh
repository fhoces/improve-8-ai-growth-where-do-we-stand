#!/bin/sh
# The same three numbers and the average, computed with awk from inputs/inputs.csv. Shares no code with code/01_tfp.py.
cd "$(dirname "$0")/.." || exit 1
awk -F, 'NR>1 { v[$1","$2]=$3 }
END {
  L=v["LaborShareAI,all"]
  b=10*v["ExpAI,baseline"]*v["ProfitableAI,baseline"]*v["LaborCostSavingsAI,baseline"]*L
  l=10*v["ExpAI,low"]*v["ProfitableAI,low"]*v["LaborCostSavingsAI,low"]*L
  h=10*v["ExpAI,high"]*v["ProfitableAI,high"]*v["LaborCostSavingsAI,high"]*L
  a=(v["study_gain,programmers"]+v["study_gain,analysts"]+v["study_gain,customer_service"])/3
  printf "baseline,%.6f\nlow_end,%.6f\nhigh_end,%.6f\naverage_of_three_studies,%.6f\n",b,l,h,a }' inputs/inputs.csv > out/second_route.csv
tail -n +2 out/results.csv | cut -d, -f1,2 | cmp -s - out/second_route.csv && echo "PASS  second route equal at six decimals" || { echo "FAIL  second route"; exit 1; }
