#!/usr/bin/env python3
"""从实测数据算带宽"""
import math,sys,json
if len(sys.argv)<4:
    print('用法: bandwidth.py <基线分> <平台最低分> <噪声sd> [k]')
    sys.exit(1)
base=float(sys.argv[1]); floor=float(sys.argv[2]); sd=float(sys.argv[3])
k=float(sys.argv[4]) if len(sys.argv)>4 else 2.0
span=base-floor
n=int(span/(k*sd))+1
bits=math.log2(n) if n>1 else 0
print(f'可用区间: {span:.2f} 分')
print(f'电平间距: {k*sd:.2f} 分 ({k}σ)')
print(f'档数:     {n}')
print(f'带宽:     {bits:.2f} bit/发')
print()
payload=float(sys.argv[5]) if len(sys.argv)>5 else 495
print(f'载荷 {payload} bit → {math.ceil(payload/bits)} 发')
