'use strict'
const fs=require('fs'), {join}=require('path'), sharp=require('sharp')
const {initializeCanvas,writePsdBuffer,readPsd}=require('./tools/node_modules/ag-psd')
const {createCanvas,ImageData}=require('@napi-rs/canvas')
initializeCanvas(createCanvas,(w,h)=>new ImageData(w,h))
const home=join(__dirname,'../../杭德市域铁路_横竖封面'),src=join(home,'设计源文件'),work=join(__dirname,'work')
async function read(file,cut=false){
    let img=sharp(file).ensureAlpha()
    const {data,info}=await img.raw().toBuffer({resolveWithObject:true})
    let x=0,y=0,w=info.width,h=info.height
    if(cut) {
        let xlo=w,xhi=0,ylo=h,yhi=0
        for(let j=0;j<h;j++)for(let k=0;k<w;k++)if(data[(j*w+k)*4+3]>0){
            xlo=Math.min(xlo,k);xhi=Math.max(xhi,k);ylo=Math.min(ylo,j);yhi=Math.max(yhi,j)
        }
        x=xlo;y=ylo;w=xhi-xlo+1;h=yhi-ylo+1
        if(!(w>0&&h>0))throw Error('empty')
    }
    let subset=data
    if(cut){
       subset=Buffer.alloc(w*h*4)
       for(let j=0;j<h;j++)data.copy(subset,j*w*4,((j+y)*info.width+x)*4,((j+y)*info.width+x+w)*4)
    }
    return {left:x,top:y,right:x+w,bottom:y+h,imageData:{width:w,height:h,data:new Uint8ClampedArray(subset.buffer,subset.byteOffset,subset.byteLength)}}
}
async function psd(p){
    const mode=p?'竖版':'横版',width=p?2160:3840,height=p?3840:2160
    const pic=join(home,mode+'_'+width+'x'+height+'.png')
    const merged=await read(pic)
    const base=await read(join(src,mode+'_无字原图.png'))
    let children=[{...base,name:'三维渲染  ·  '+(p?'山间来车':'晨光出弯')}]
    for(const [k,name] of ['题字  ·  杭德市域铁路','朱印  ·  江南','副标题  ·  从西湖，到莫干山下'].entries()){
        const obj=await read(join(work,mode+k+'.png'),true)
        children.push({name,...obj,opacity:1,blendMode:'normal'})
    }
    const doc={width,height,children,imageData:merged.imageData, imageResources:{resolutionInfo:{horizontalResolution:144,horizontalResolutionUnit:'PPI',widthUnit:'Inches',verticalResolution:144,verticalResolutionUnit:'PPI',heightUnit:'Inches'}}}
    const fname=join(src,mode+'_分层封面.psd')
    const bytes=writePsdBuffer(doc,{noBackground:false,trimImageData:false})
    fs.writeFileSync(fname,bytes)
    const check=readPsd(fs.readFileSync(fname),{useImageData:true,skipThumbnail:true,throwForMissingFeatures:true})
    if(check.children.length!==4 || check.width!==width || check.height!==height)throw Error('Sizes or layer count')
    if(Buffer.compare(Buffer.from(merged.imageData.data),Buffer.from(check.imageData.data))!==0)throw Error('flattened file mismatch')
    for(let i=0;i<children.length;i++){
        let c=check.children[i],a=children[i]
        if(c.name!==a.name||c.left!==a.left||c.top!==a.top||Buffer.compare(Buffer.from(a.imageData.data),Buffer.from(c.imageData.data))!==0)throw Error('layer mismatch '+i)
    }
    let layers=check.children.slice(1).map(l=>({input:Buffer.from(l.imageData.data),raw:{width:l.imageData.width,height:l.imageData.height,channels:4},left:l.left,top:l.top}))
    const recomposed=await sharp(Buffer.from(check.children[0].imageData.data),{raw:{width,height,channels:4}}).composite(layers).raw().toBuffer()
    let diff=0,sum=0
    for(let i=0;i<recomposed.length;i++) {const d=Math.abs(recomposed[i]-check.imageData.data[i]);diff=Math.max(d,diff);sum+=d}
    if(diff>2)throw Error('recompose mismatch '+diff)
    console.log(fname,bytes.length,'mode',check.colorMode,'max',diff,'MAE',sum/recomposed.length)
    return {file:fname,bytes:bytes.length,layers:check.children.map(({name,left,top,right,bottom})=>({name,left,top,right,bottom})),maxError:diff,meanError:sum/recomposed.length}
}
async function preview(){
    const w1=1024,w2=324,H=576,seam=10
    const [l,p]=await Promise.all(['横版_3840x2160.png','竖版_2160x3840.png'].map(q=>sharp(join(home,q)).resize({height:H}).png().toBuffer()))
    await sharp({create:{width:w1+w2+seam,height:H,channels:3,background:'#fbf9f6'}}).composite([{input:l,left:0,top:0},{input:p,left:w1+seam,top:0}]).withIccProfile('srgb').jpeg({quality:96,mozjpeg:true,chromaSubsampling:'4:4:4'}).toFile(join(home,'封面预览.jpg'))
}
;(async()=>{
    await preview()
    const checks=[await psd(false),await psd(true)]
    fs.writeFileSync(join(work,'psd-check.json'),JSON.stringify(checks,null,2))
})().catch(e=>{console.error(e);process.exit(1)})
