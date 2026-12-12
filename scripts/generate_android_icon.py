import os, sys
import cairosvg
from PIL import Image
svg_path=sys.argv[1]
out='android/app/src/main/res'
os.makedirs(out,exist_ok=True)
densities={'mdpi':48,'hdpi':72,'xhdpi':96,'xxhdpi':144,'xxxhdpi':192}
png=cairosvg.svg2png(url=svg_path,output_width=512,output_height=512)
tmp='/tmp/wisam_icon.png'
open(tmp,'wb').write(png)
for density,size in densities.items():
    folder=os.path.join(out,'mipmap-'+density)
    os.makedirs(folder,exist_ok=True)
    im=Image.open(tmp).convert('RGBA').resize((size,size),Image.Resampling.LANCZOS)
    for name in ('ic_launcher.png','ic_launcher_round.png','ic_launcher_foreground.png'):
        im.save(os.path.join(folder,name),optimize=True)
os.makedirs(os.path.join(out,'mipmap-anydpi-v26'),exist_ok=True)
os.makedirs(os.path.join(out,'values'),exist_ok=True)
open(os.path.join(out,'values','ic_launcher_background.xml'),'w').write('<resources><color name="ic_launcher_background">#071326</color></resources>')
xml='''<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android"><background android:drawable="@color/ic_launcher_background"/><foreground android:drawable="@mipmap/ic_launcher_foreground"/></adaptive-icon>'''
for name in ('ic_launcher.xml','ic_launcher_round.xml'):
    open(os.path.join(out,'mipmap-anydpi-v26',name),'w').write(xml)
print('Launcher icons generated')
