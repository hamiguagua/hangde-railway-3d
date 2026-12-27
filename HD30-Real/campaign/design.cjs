'use strict'
const {createCanvas, loadImage, GlobalFonts} = require('@napi-rs/canvas')
const fs = require('fs'), path=require('path'), sharp=require('sharp')
const join=path.join
const top=join(__dirname,'../../杭德市域铁路_横竖封面')
const src=join(top,'设计源文件')
const proof=join(__dirname,'proof')
const work=join(__dirname,'work')
for (const d of [proof,src,work]) fs.mkdirSync(d,{recursive:true})
GlobalFonts.registerFromPath('C:/Windows/Fonts/STZHONGS.TTF','HuaSong')
GlobalFonts.registerFromPath('C:/Windows/Fonts/STKAITI.TTF','HwKai')
GlobalFonts.registerFromPath('C:/Windows/Fonts/msyhbd.ttc','YaBd')
GlobalFonts.registerFromPath('C:/Windows/Fonts/simkai.ttf','Kai')
const paint={
  ink:'#102532',
  body:'#20303a',
  gild:'#915527',
  cinnabar:'#bc3924',
  paper:'#fff5da'
}
function glyph(c,char,x,y,h,font,weight=0) {
    c.font=h+'px '+font
    c.textAlign='center'
    const m=c.measureText(char)
    const base=y+Math.round((m.actualBoundingBoxAscent-m.actualBoundingBoxDescent)/2)
    if(weight>0){ c.strokeStyle=c.fillStyle;c.lineJoin='round'; c.lineWidth=weight; c.strokeText(char,x,base) }
    c.fillText(char,x,base)
}
function mark(c,x,y,w,h) {
    c.save()
    c.translate(x,y); c.rotate(.023)
    c.fillStyle=paint.cinnabar
    c.beginPath(); c.roundRect(-w/2,-h/2,w,h,w*.122); c.fill()
    c.strokeStyle=paint.paper;c.lineWidth=w*.021
    c.beginPath();c.roundRect(-.436*w,-h/2+w*.064,w*.872,h-.128*w,w*.077);c.stroke()
    c.fillStyle=paint.paper
    glyph(c,'江',0,-h*.20,w*.831,'Kai',w*.012)
    glyph(c,'南',0, h*.201,w*.831,'Kai',w*.012)
    c.restore()
}
function line(c,x,y,x2,y2,w) {
    c.beginPath();c.strokeStyle=c.fillStyle;c.lineWidth=w;c.moveTo(x,y);c.lineTo(x2,y2);c.stroke()
}
function subtitle(c,{sp,px,py,arm,track,type='HuaSong',bold=.018}) {
    let txt=[...'从西湖，到莫干山下']
    const space=(1+track)*sp
    c.fillStyle=paint.body
    txt.forEach((ch,i)=>{
        let x=(i-4)*space+px+((i<3)?.21:i==3?.22:-.095)*sp
        if(ch==='，'){c.font=sp+'px '+type;c.fillText(ch,x,py+.292*sp)}
        else glyph(c,ch,x,py,sp,type,bold*sp)
    })
    c.fillStyle=paint.gild
    for (let d of [-1,1]) {
        let x=px+d*(4*space+1.02*sp),x1=x+d*arm
        line(c,x,py,x1,py,sp*.05)
        c.beginPath(); c.arc(x1+d*sp*.131,py,sp*.128,0,2*Math.PI)
        c.lineWidth=.062*sp;c.strokeStyle=c.fillStyle;c.stroke()
    }
}
function settings(p,id){
    if(id===3) return p?
    {w:.811,x:.47,y:.156,sw:68,sh:124,sx:.904,sy:.164,sp:80,px:1080,py:919,arm:228,track:.36}:
    {w:.475,x:.291,y:.145,sw:70,sh:123,sx:.548,sy:.151,sp:71,px:1131,py:587,arm:216,track:.383}
    if(id===1) return p?
    {w:.801,x:.472,y:.145,sw:66,sh:116,sx:.89,sy:.16,sp:79,px:1080,py:885,arm:232,track:.31}:
    {w:.464,x:.280,y:.138,sw:68,sh:120,sx:.519,sy:.148,sp:70,px:1092,py:557,arm:222,track:.33}
    return p?
    {w:.84,x:.481,y:.153,sw:69,sh:122,sx:.917,sy:.157,sp:76,px:1080,py:924,arm:241,track:.4}:
    {w:.494,x:.293,y:.133,sw:70,sh:122,sx:.55,sy:.146,sp:69,px:1124,py:564,arm:234,track:.408}
}
async function artwork(input,id,out=false) {
    const filename=join(out?join(__dirname,'frames'):proof,input+'.png')
    let file=sharp(filename)
    const meta=await file.metadata()
    const p=meta.width<meta.height, W=p?2160:3840,H=p?3840:2160
    const s=settings(p,id)
    const art=await loadImage(join(src,'杭德市域铁路_书法片名.png'))
    const dw=Math.round(W*s.w),dh=Math.round(art.height*dw/art.width)
    const l0=createCanvas(W,H),l1=createCanvas(W,H),l2=createCanvas(W,H)
    let c=l0.getContext('2d')
    c.imageSmoothingEnabled=true;c.imageSmoothingQuality='high'
    c.drawImage(art,Math.round(W*s.x-dw/2),Math.round(H*s.y-dh/2),dw,dh)
    c.globalCompositeOperation='source-in';c.fillStyle=paint.ink;c.fillRect(0,0,W,H)
    mark(l1.getContext('2d'),W*s.sx,H*s.sy,s.sw,s.sh)
    subtitle(l2.getContext('2d'),s)
    const layers=[l0,l1,l2]
    const lab=createCanvas(W,H), lc=lab.getContext('2d')
    for (let x of layers)lc.drawImage(x,0,0)
    const overlay=lab.toBuffer('image/png')
    const overlayFit=out?overlay:await sharp(overlay).resize(meta.width).png().toBuffer()
    const layered=await file.composite([{input:overlayFit}]).png().toBuffer()
    const result=await sharp(layered).removeAlpha().withIccProfile('srgb').png({compressionLevel:8}).toBuffer()
    if (!out){
        await sharp(result).resize({width:p?540:960}).jpeg({quality:95,chromaSubsampling:'4:4:4'}).toFile(join(proof,input+'_design'+id+'.jpg'))
        return
    }
    const mode=p?'竖版':'横版'
    fs.writeFileSync(join(src,mode+'_透明标题.png'),overlay)
    fs.copyFileSync(filename,join(src,mode+'_无字原图.png'))
    fs.writeFileSync(join(top,mode+'_'+W+'x'+H+'.png'),result)
    await sharp(result).resize(W/2).withIccProfile('srgb').jpeg({quality:96,chromaSubsampling:'4:4:4',mozjpeg:true}).toFile(join(top,mode+'_'+W/2+'x'+H/2+'.jpg'))
    for(let i=0;i<layers.length;i++) fs.writeFileSync(join(work,mode+i+'.png'),layers[i].toBuffer('image/png'))
}
;(async()=>{for (const q of process.argv.slice(2)){
    const [input,id,flag]=q.split(':')
    await artwork(input,+id,flag==='out')
    console.log('OK',q)
}})().catch(e=>{console.error(e);process.exit(1)})
