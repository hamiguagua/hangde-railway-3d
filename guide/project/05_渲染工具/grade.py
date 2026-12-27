"""SDR finish on sRGB source frames. All image detail comes from Cycles."""
def lamp_pass(src,target,dim,a,z):
    spans=[(max(b,a)-a,min(e,z)-a) for b,e in ((166,215),(289,357),(745,805)) if b<=z and e>=a]
    if not spans:
        return ''
    gate='' if spans==[(0,z-a)] else ":enable='" + '+'.join('between(n,%d,%d)'%s for s in spans) + "'"
    # A high shoulder isolates small clipped sources on the train. Preserve the driver's display.
    return (
     '[%s]format=gbrp,split[detail][sense];'%src+
     '[sense]scale=960:540:flags=area,format=gbrp,colorchannelmixer=rr=.23:rg=.65:rb=.12:gr=.23:gg=.65:gb=.12:br=.23:bg=.65:bb=.12,'+
     "curves=interp=pchip:all='0/0 .805/0 .898/.085 .961/.81 1/1',split[lu][field];"+
     "[field]scale=64:36:flags=fast_bilinear,format=gray,geq=lum='34+221*clip((Y/H-.312)*8,0,1)*clip((X/W-.23)*7,0,1)*clip((.94-X/W)*8,0,1)',scale=960:540:flags=bilinear,format=gbrp[mask];"+
     '[lu][mask]blend=all_mode=multiply,split[p1][p2];'+
     '[p1]gblur=sigma=4.8:steps=3[s1];[p2]gblur=sigma=24.5:steps=3[s2];'+
     '[s1][s2]blend=all_mode=addition:all_opacity=.90,colorchannelmixer=rr=.77:gg=.935:bb=1.28,scale='+dim+':flags=bilinear,format=gbrp[psf];'+
     '[detail][psf]blend=all_mode=screen:all_opacity=.87'+gate+'[%s];'%target)

def grade(src='0:v',target='base',width=3840,a=0,z=0):
    h=width*9//16
    dim='%d:%d'%(width,h)
    lamps=lamp_pass(src,'lens',dim,a,z)
    if lamps:src='lens'
    # Threshold at the bright end of the AgX curve. Use RGB before YUV so colored LEDs keep their hues.
    return (lamps+"[%s]format=gbrp,split[full][hi];"%src+
    "[hi]scale=640:360:flags=area,format=gbrp,curves=all='0/0 0.57/0 0.71/0.068 0.83/0.27 0.94/0.65 1/0.95',gblur=sigma=7.95:steps=3,scale="+dim+":flags=bicubic,format=gbrp[bloom];"+
    "[full][bloom]blend=all_mode=screen:all_opacity=0.147,curves=all='0/0.016 0.134/0.13 0.247/0.237 0.513/0.535 0.822/0.841 1/0.992',"+
    "colorbalance=rs=-0.005:gs=0.003:bs=0.014:rm=0.006:gm=0.001:bm=-0.004:rh=0.008:gh=0.002:bh=-0.008:pl=0,"+
    "format=yuv444p,eq=saturation=1.058,vignette=angle=PI/10.4:eval=init:dither=1,unsharp=5:5:0.195:3:3:0.018,noise=c0s=2:c0f=t+u:c0_seed=7629,setsar=1[%s]"%target)
