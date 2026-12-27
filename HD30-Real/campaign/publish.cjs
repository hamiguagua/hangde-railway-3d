const assert=require('assert').strict,fs=require('fs'),sharp=require('sharp'),{join}=require('path')
const home=join(__dirname,'../../杭德市域铁路_横竖封面')
const src=join(home,'设计源文件'),proof=join(__dirname,'proof')
const info=[]
async function view(f,w,h){
    const m=await sharp(f).metadata()
    assert(m.width===w&&m.height===h, 'frame dimensions '+f)
    const {data,info:sz}=await sharp(f).removeAlpha().raw().toBuffer({resolveWithObject:true})
    assert(data.length===w*h*3)
    info.push({name:f.replace(home+'\\',''),w,h,depth:m.depth,space:m.space,alpha:m.hasAlpha,profile:m.hasProfile,len:fs.statSync(f).size})
    return data
}
async function prepare(mode,w,h){
    const label=mode+'_'+w+'x'+h+'.png'
    const png=join(home,label),jpg=join(home,mode+'_'+(w/2)+'x'+(h/2)+'.jpg')
    let q=95,bytes
    do{
        bytes=await sharp(png).resize(w/2).withIccProfile('srgb').jpeg({quality:q,chromaSubsampling:'4:4:4',mozjpeg:true}).toBuffer()
        q--
    } while(bytes.length>=990000 && q>87)
    fs.writeFileSync(jpg,bytes)
    const ref=await view(png,w,h)
    await view(jpg,w/2,h/2)
    const under=join(src,mode+'_无字原图.png'),ink=join(src,mode+'_透明标题.png')
    await view(under,w,h)
    await view(ink,w,h)
    const top=await sharp(under).composite([{input:ink}]).png().toBuffer()
    const composite=await sharp(top).removeAlpha().raw().toBuffer()
    assert(Buffer.compare(composite,ref)===0,'title composition')
    const test=join(proof,'verify_'+mode+'.png')
    const sm=f=>sharp(f).resize({width:w/15,height:h/15}).removeAlpha().raw().toBuffer()
    const [cut,again]=await Promise.all([sm(under),sm(test)])
    let sum=0
    for(let i=0;i<cut.length;i++)sum+=Math.abs(cut[i]-again[i])
    const mae=sum/cut.length
    assert(mae<4, 'reopen')
    console.log(mode,'JPG quality',q+1,'bytes',bytes.length,'reopened MAE',mae)
}
;(async()=>{
    await prepare('横版',3840,2160)
    await prepare('竖版',2160,3840)
    await view(join(home,'封面预览.jpg'),1358,576)
    fs.writeFileSync(join(__dirname,'work/output-check.json'),JSON.stringify(info,null,2))
})().catch(e=>{console.error(e);process.exit(1)})
