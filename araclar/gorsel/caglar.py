"""giriş sayfasındaki çağ listesi için küçük ev resimleri: gorsel/caglar.webp (altı kare, 124x108)"""
import os
from PIL import Image
C = os.environ.get('CIKTI', '/tmp/gorsel'); R = Image.new('RGBA', (124 * 6, 108))
for i in range(6):
    m = Image.open(f'{C}/ev{i + 5}0.png').convert('RGBA'); m = m.crop(m.getchannel('A').point(lambda v: 255 * (v > 90)).getbbox()); m.thumbnail((120, 104), Image.LANCZOS); R.alpha_composite(m, (i * 124 + (124 - m.width) // 2, 106 - m.height))
R.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../gorsel/caglar.webp'), quality=86, method=6)
