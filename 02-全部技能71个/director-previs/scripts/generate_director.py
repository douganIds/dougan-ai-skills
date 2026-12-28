#!/usr/bin/env python3
"""导演图库组合生成入库：每天十几个（10-19，目标15），签名去重别重复。
用法: python3 generate_director.py [--count 15] [--date YYYY-MM-DD] [--dry-run]
只写文本，不生图。"""
import argparse, random, re, sys
from datetime import date
from pathlib import Path
LIB = Path.home()/"workspace/custom-skills/director-previs/references/导演图库.md"
# 分类: (图型, 画法, 锁什么, 适合, 检查)
CATS={
"站位类":[("斜对角站位图","两人斜对角+中间锚点物","对峙张力不换边","审案/谈判","左右顺序一致"),("高低错落站位图","前后排高低错落标头顶线","群像不遮脸","排队/合影","每张脸可见"),("围桌站位图","圆桌各座位点位标名","座次不漂移","家宴/会议","座位逐镜不变")],
"机位类":[("双机位俯视图","A/B机位点+朝向锥同图","正反打不跳轴","对话","两机位轴线同侧"),("低机位仰拍图","机位高度+仰角标死","气势/压迫感","判官升堂/揭晓","不拍到天花板穿帮"),("高机位俯拍图","俯角+画框范围标死","全场秩序","市集/舞蹈","人物不重叠")],
"运镜类":[("横移跟随轨迹图","横移线+人物画框位置锁","跟随不丢人","街景/送货","人物不跑出画"),("升降镜头图","升降高度起止标死","揭晓全貌","场景建立","升降不抖"),("手持呼吸感图","微晃幅度上限标死","真实感不晕","纪录/日常","晃动不过量")],
"连戏类":[("服装连戏图","每镜服装Hex逐项核对表","不变装不变色","全类型","Hex逐字复用"),("伤妆状态图","状态变化阶段标镜号","状态不跳变","受伤/变装","阶段顺序对"),("昼夜连戏图","时段光色逐镜标死","时段不乱跳","跨时段剧情","光色渐变有交代")],
"表情类":[("微表情递进图","触发→藏→泄漏→压回四格","心理外化","心声/心虚","嘴唇紧闭不动"),("夸张表情落点图","表情峰值帧+定格半拍","喜剧落点","电视购物","不平淡不卡通")],
"道具类":[("道具特写插入图","插入镜机位+文字方向","文字正向可读","签字/举盒","无倒置糊字"),("道具交接图","交接手位+视线标死","交接不穿帮","递茶/递盒","手部完整")],
"空间类":[("门口进出图","门位置+进出路线箭头","进出不穿墙","进场/退堂","路线合逻辑"),("窗边光位图","窗光方向+人物朝向","光影一致","家居/办公室","影子方向不变")],
"结尾类":[("切黑留白图","末镜停点+切黑帧标死","留遐想","悬念结尾","不把话说死"),("大全景收尾图","拉远轨迹+全员点位","收工完整","审案退堂","全员在画内")],
}
VARIANTS=[("",""),("·夜景版","夜景光位"),("·多人版","多人点位"),("·特写版","特写机位"),("·大全景版","大全景画框")]
def existing():
    t=LIB.read_text(encoding="utf-8") if LIB.exists() else ""
    nums=[int(x) for x in re.findall(r"^(\d+)\.\s*\[",t,re.M)]
    names=set(re.findall(r"^\d+\.\s*\[[^\]]+\]\s*([^：:\n]+)",t,re.M))
    return t,(max(nums) if nums else 0),{n.strip() for n in names}
def main():
    ap=argparse.ArgumentParser();ap.add_argument("--count",type=int,default=15);ap.add_argument("--date",default=str(date.today()));ap.add_argument("--dry-run",action="store_true");a=ap.parse_args()
    if not 10<=a.count<=19: print("count须10-19（十几个就行）",file=sys.stderr);return 2
    text,start,names=existing(); rng=random.Random(a.date+"director")
    pool=[(cat,)+it for cat,items in CATS.items() for it in items]
    rng.shuffle(pool); out=[]; n=start
    for suffix,note in VARIANTS:
        for cat,name,how,lock,fit,chk in pool:
            if len(out)>=a.count: break
            full=name+suffix
            if full in names: continue
            names.add(full); n+=1
            extra=f"（{note}）" if note else ""
            out.append(f"{n}. [{cat}] {full}：{how}{extra}｜锁{lock}｜{fit}｜检查{chk}")
        if len(out)>=a.count: break
    if len(out)<a.count: print(f"只生成{len(out)}个，不足{a.count}",file=sys.stderr);return 1
    block=f"\n## 自动组合入库 {a.date}（新增{len(out)}个，去重）\n"+"\n".join(out)+"\n"
    if a.dry_run: print(block); print(f"dry-run 新增{len(out)} 总数将达{n}")
    else:
        LIB.write_text(text.rstrip()+"\n"+block,encoding="utf-8")
        print(f"已入库{len(out)}个，总数{n} -> {LIB}")
    return 0
if __name__=="__main__": sys.exit(main())
