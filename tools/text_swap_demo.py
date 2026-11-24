import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
IMG="/tmp/claude-0/-home-user-PL-VideoRepurposing/ff423c08-49e4-5d85-bea8-ee6287747138/images"
OUT="/tmp/claude-0/-home-user-PL-VideoRepurposing/ff423c08-49e4-5d85-bea8-ee6287747138/scratchpad/demo"
FONT="/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
def font(sz): return ImageFont.truetype(FONT, sz, index=2)

def text_mask(img, boxes):
    h,w=img.shape[:2]; m=np.zeros((h,w),np.uint8)
    for (x0,y0,x1,y1) in boxes:
        roi=img[y0:y1,x0:x1]
        g=cv2.cvtColor(roi,cv2.COLOR_BGR2GRAY)
        white=(g>238).astype(np.uint8)*255
        # keep only white blobs, then grow to swallow the dark drop shadow
        white=cv2.dilate(white,np.ones((3,3),np.uint8),1)
        grown=cv2.dilate(white,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)),1)
        m[y0:y1,x0:x1]=np.maximum(m[y0:y1,x0:x1],grown)
    return m

def shadow_text(im, xy_center, lines, size, lh):
    d=ImageDraw.Draw(im); f=font(size)
    cx,cy=xy_center; total=lh*len(lines); y=cy-total//2
    layer=Image.new("RGBA",im.size,(0,0,0,0)); ld=ImageDraw.Draw(layer)
    for ln in lines:
        tw=d.textlength(ln,font=f); x=cx-tw/2
        ld.text((x+6,y+7),ln,font=f,fill=(0,0,0,200))
        y+=lh
    layer=layer.filter(ImageFilter.GaussianBlur(3))
    im.alpha_composite(layer)
    d=ImageDraw.Draw(im); y=cy-total//2
    for ln in lines:
        tw=d.textlength(ln,font=f); x=cx-tw/2
        d.text((x,y),ln,font=f,fill=(255,255,255,255),stroke_width=3,stroke_fill=(30,30,30,255))
        y+=lh

def save(im,name,w=540):
    im=im.convert("RGB"); r=w/im.width
    im.resize((w,int(im.height*r)),Image.LANCZOS).save(f"{OUT}/{name}.jpg",quality=78)

# ---- Frame 4: question caption on wall + shirt
f4=cv2.imread(f"{IMG}/4.jpg")
b4=[(30,860,1040,1125)]
m4=text_mask(f4,b4)
ov=f4.copy(); ov[m4>0]=(40,40,235)
cv2.imwrite(f"{OUT}/f4_mask_full.jpg",cv2.addWeighted(f4,0.45,ov,0.55,0))
clean4=cv2.inpaint(f4,m4,9,cv2.INPAINT_TELEA)
cv2.imwrite(f"{OUT}/f4_clean_full.jpg",clean4)
p=Image.fromarray(cv2.cvtColor(clean4,cv2.COLOR_BGR2RGB)).convert("RGBA")
shadow_text(p,(540,990),["手机最常见的","损坏类型是什么？"],92,112)
save(Image.open(f"{IMG}/4.jpg"),"f4_before"); save(Image.open(f"{OUT}/f4_mask_full.jpg"),"f4_mask")
save(Image.open(f"{OUT}/f4_clean_full.jpg"),"f4_clean"); save(p,"f4_after")

# ---- Frame 5: big subtitle over shirt/hands
f5=cv2.imread(f"{IMG}/5.jpg")
b5=[(270,1395,810,1630)]
m5=text_mask(f5,b5)
ov=f5.copy(); ov[m5>0]=(40,40,235)
cv2.imwrite(f"{OUT}/f5_mask_full.jpg",cv2.addWeighted(f5,0.45,ov,0.55,0))
clean5=cv2.inpaint(f5,m5,9,cv2.INPAINT_TELEA)
cv2.imwrite(f"{OUT}/f5_clean_full.jpg",clean5)
p=Image.fromarray(cv2.cvtColor(clean5,cv2.COLOR_BGR2RGB)).convert("RGBA")
shadow_text(p,(540,1510),["通常第一个"],130,150)
save(Image.open(f"{IMG}/5.jpg"),"f5_before"); save(Image.open(f"{OUT}/f5_mask_full.jpg"),"f5_mask")
save(Image.open(f"{OUT}/f5_clean_full.jpg"),"f5_clean"); save(p,"f5_after")

# ---- Frame 1: title card (opaque box -> no inpaint needed, rebuild template)
f1=Image.open(f"{IMG}/1.jpg").convert("RGBA")
d=ImageDraw.Draw(f1)
# black card with red slanted bars, same geometry as original
d.polygon([(105,940),(1020,935),(1020,1335),(105,1345)],fill=(0,0,0,255))
d.polygon([(560,935),(1020,935),(1020,962),(540,948)],fill=(230,20,20,255))
d.polygon([(105,1318),(520,1328),(540,1345),(105,1345)],fill=(230,20,20,255))
shadow_text(f1,(560,1140),["手机最常见的","3大问题"],118,150)
# keep the original emoji sticker layered on top
orig=Image.open(f"{IMG}/1.jpg").convert("RGBA")
st=orig.crop((900,1235,1110,1430)); f1.alpha_composite(st,(900,1235))
save(Image.open(f"{IMG}/1.jpg"),"f1_before"); save(f1,"f1_after")
save(Image.open(f"{IMG}/2.jpg"),"f2_tiktok"); save(Image.open(f"{IMG}/3.jpg"),"f3_type")
# crops for compression comparison
a=Image.open(f"{IMG}/1.jpg").crop((380,380,780,680)).resize((400,300)); a.save(f"{OUT}/crop_master.jpg",quality=85)
b=Image.open(f"{IMG}/2.jpg").resize((1125,2000)).crop((380,380,780,680)).resize((400,300)); b.save(f"{OUT}/crop_tiktok.jpg",quality=85)
print("ok")
