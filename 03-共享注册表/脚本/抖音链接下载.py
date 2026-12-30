#!/usr/bin/env python3
# 抖音分享链接下载（H5分享页解析，无需登录；仅供个人拆解学习）
import sys, re, json, urllib.request, subprocess, os
def grab(url, out='原视频.mp4'):
    req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X) AppleWebKit/605.1.15'})
    final=urllib.request.urlopen(req,timeout=30).geturl()
    vid=re.search(r'video/(\d+)',final).group(1)
    share=f'https://www.iesdouyin.com/share/video/{vid}/'
    html=urllib.request.urlopen(urllib.request.Request(share,headers=req.headers),timeout=30).read().decode('utf-8','ignore')
    data=json.loads(re.search(r'window\._ROUTER_DATA\s*=\s*(\{.*?\})\s*</script>',html,re.S).group(1))
    s=json.dumps(data)
    uri=re.search(r'"play_addr":\s*\{"uri":\s*"([^"]+)"',s).group(1)
    play=f'https://aweme.snssdk.com/aweme/v1/play/?line=0&ratio=720p&video_id={uri}'
    subprocess.run(['curl','-L','-A','Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X)','-o',out,play],check=True)
    print(out, os.path.getsize(out))
if __name__=='__main__':
    grab(sys.argv[1], sys.argv[2] if len(sys.argv)>2 else '原视频.mp4')
