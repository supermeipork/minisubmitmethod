#!/usr/bin/env python3
"""设计非均匀电平表：让每档恰好间隔 k*sigma 分"""
import math,json,sys

T=3.21; TVIS=4.0; BASE_HID=4.594
ITER=35; NS=2.041e-3

def score(D, t_vis=TVIS, base_hid=BASE_HID):
    th = base_hid + D*ITER*NS
    tavg = (5*t_vis + 45*th)/50
    return 100/(1+math.log(tavg/T,1.5)) if tavg>T else 100

def design(n_levels, sigma=1.09, k=2.0, d_max=50000):
    step = k*sigma
    levels=[0.0]; target=score(0)
    for _ in range(n_levels-1):
        target -= step
        if target < 7: break
        lo,hi = levels[-1], d_max
        for _ in range(80):
            mid=(lo+hi)/2
            if score(mid) > target: lo=mid
            else: hi=mid
        levels.append((lo+hi)/2)
    return levels

if __name__=='__main__':
    sigma = float(sys.argv[1]) if len(sys.argv)>1 else 1.09
    k = float(sys.argv[2]) if len(sys.argv)>2 else 2.0
    lv = design(30, sigma, k)
    print(f'# sigma={sigma} k={k}')
    print(f'# 档数={len(lv)}  D范围=[{lv[0]:.1f}, {lv[-1]:.1f}]')
    print(f'# 分数范围=[{score(lv[0]):.2f}, {score(lv[-1]):.2f}]')
    print(f'# 带宽={math.log2(len(lv)):.2f} bit/发')
    print(json.dumps([round(x,1) for x in lv]))
