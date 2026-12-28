#!/usr/bin/env python3
import argparse, math
p=argparse.ArgumentParser(description='按剧本推荐视频时长')
p.add_argument('--dialogue-chars',type=int,default=0)
p.add_argument('--heart-chars',type=int,default=0)
p.add_argument('--heart-lines',type=int,default=0)
p.add_argument('--actions',type=int,default=0)
p.add_argument('--reactions',type=int,default=0)
p.add_argument('--ad-chars',type=int,default=0)
p.add_argument('--scenes',type=int,default=0)
p.add_argument('--speaking-characters',type=int,default=0)
p.add_argument('--key-props',type=int,default=0)
p.add_argument('--state-images',type=int,default=0)
a=p.parse_args()
dialogue=a.dialogue_chars/4.5
heart=max(a.heart_chars/3.8, a.heart_lines*3.2)
actions=a.actions*0.7
reactions=a.reactions*0.6
ad=(a.ad_chars/4.5+0.5) if a.ad_chars else 0
assets=max(0,a.scenes-1)*1.5+max(0,a.speaking_characters-2)*0.5+a.key_props*0.3+a.state_images*0.5
script_total=dialogue+heart+actions+reactions+ad+1.0
total=max(script_total, script_total*0.85+assets)
tiers=[(12,'10-15s',1),(22,'20s左右',2),(34,'30s左右',2),(50,'45s左右',3),(68,'60s左右',4),(95,'75-90s',6)]
rec=next((t,s) for lim,t,s in tiers if total<=lim) if total<=95 else ('先拆集/删台词',0)
print(f'台词{a.dialogue_chars}字≈{dialogue:.1f}s 心声{a.heart_lines}处≈{heart:.1f}s 动作{a.actions}个≈{actions:.1f}s 反应{a.reactions}处≈{reactions:.1f}s 广告≈{ad:.1f}s 资产图校验≈{assets:.1f}s 收尾1.0s')
print(f'计算总时长≈{total:.1f}s 推荐:{rec[0]} 分段:{rec[1]}段x约15s' if rec[1] else f'计算总时长≈{total:.1f}s 推荐:{rec[0]}')
