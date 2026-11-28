Add-Type -AssemblyName System.Drawing
$out = Join-Path $PSScriptRoot '../문서/네이버-코딩가이드/20261128_09개/20261128_갤럭시-Z-폴드9/images'
[void][IO.Directory]::CreateDirectory($out)
$fonts = New-Object Drawing.Text.PrivateFontCollection
$fonts.AddFontFile('C:/Windows/Fonts/NotoSansKR-VF.ttf')
$family = $fonts.Families[0]
function Start-Canvas($w,$h) {
 $script:b = New-Object Drawing.Bitmap $w,$h
 $script:g = [Drawing.Graphics]::FromImage($b)
 $g.SmoothingMode = 'AntiAlias'; $g.TextRenderingHint = 'AntiAliasGridFit'
 $g.Clear([Drawing.ColorTranslator]::FromHtml('#F4F6F8'))
 $pen = New-Object Drawing.Pen ([Drawing.ColorTranslator]::FromHtml('#E4E9EF')),1
 for($x=0;$x -lt $w;$x+=60){$g.DrawLine($pen,$x,0,$x,$h)}
 for($y=0;$y -lt $h;$y+=60){$g.DrawLine($pen,0,$y,$w,$y)}
 $pen.Dispose()
}
function Txt($s,$x,$y,$size=40,$color='#202A36') {
 $f = New-Object Drawing.Font $family,$size,([Drawing.FontStyle]::Regular),([Drawing.GraphicsUnit]::Pixel)
 $brush = New-Object Drawing.SolidBrush ([Drawing.ColorTranslator]::FromHtml($color))
 $g.DrawString($s,$f,$brush,[single]$x,[single]$y); $f.Dispose();$brush.Dispose()
}
function Line($x1,$y1,$x2,$y2,$col='#2A59D1',$width=6,$dash=$false) {
 $p = New-Object Drawing.Pen ([Drawing.ColorTranslator]::FromHtml($col)),$width
 if($dash){$p.DashStyle='Dash'}
 $g.DrawLine($p,$x1,$y1,$x2,$y2);$p.Dispose()
}
function Rect($x,$y,$w,$h,$col) {
 $br=New-Object Drawing.SolidBrush ([Drawing.ColorTranslator]::FromHtml($col));$g.FillRectangle($br,$x,$y,$w,$h);$br.Dispose()
}
function Save($name) {$b.Save((Join-Path $out $name),[Drawing.Imaging.ImageFormat]::Png);$g.Dispose();$b.Dispose()}
Start-Canvas 1080 1160
Txt 'GALAXY FOLD / 공개와 출시' 70 45 36 '#2A59D1'
Txt '발표한 날 ≠ 살 수 있는 날' 70 110 56
Txt '전작 폴드8의 실제 일정' 70 205 42
Line 115 330 115 710
$rows=@(@('7월 22일','제품 공개','2026년 · 현지 날짜'),@('7월 28일','국내 사전 판매 시작','8월 3일까지 진행'),@('8월 7일','국내 정식 출시','공개·예약과 구분'))
for($i=0;$i -lt 3;$i++){
 $yy=300+$i*170
 Rect 101 ($yy+22) 28 28 '#2A59D1'
 Txt $rows[$i][0] 175 $yy 48 '#2A59D1';Txt $rows[$i][1] 450 $yy 46
 Txt $rows[$i][2] 175 ($yy+65) 36 '#536173'
}
Line 70 825 1010 825 '#D19A71' 4 $true
Txt '폴드9 / 2027년 여름 전망' 70 870 48 '#8F512A'
Txt '국내 사전예약일·출시일은 미정' 70 950 42
Txt '전작과 같은 날짜·간격을 뜻하지 않음' 70 1030 36 '#536173'
Save '02-공개와-출시.png'
Start-Canvas 1080 1000
Txt 'GALAXY FOLD / 국내 가격 기준선' 70 45 36 '#2A59D1'
Txt '전작은 모델마다 가격이 달랐다' 70 115 53
Txt '256GB · 2026년 출시 당시 출고가' 70 205 40
Txt '갤럭시 Z 폴드8' 70 310 46
Rect 70 395 666 60 '#2A59D1'
Txt '2,278,100원' 70 475 62 '#2A59D1'
Txt '갤럭시 Z 폴드8 울트라' 70 610 46
Rect 70 695 754 60 '#B36D40'
Txt '2,577,300원' 70 775 62 '#8F512A'
Txt '폴드9 예상 가격·현재 할인 판매가가 아님' 70 905 36 '#536173'
Save '03-전작-국내-출고가.png'
Start-Canvas 1600 234
Rect 0 0 1600 200 '#E9EEF8'
Line 90 55 90 145 '#2A59D1' 8
Line 90 145 150 145 '#2A59D1' 8
Txt 'READ NEXT' 210 25 28 '#2A59D1'
Txt '함께 보면 좋은 글' 205 65 62
Txt '스마트폰 이야기, 이어서 읽어 보세요' 825 105 34 '#536173'
Line 1480 60 1510 90 '#2A59D1' 7
Line 1510 90 1540 60 '#2A59D1' 7
$brush=New-Object Drawing.SolidBrush ([Drawing.ColorTranslator]::FromHtml('#E9EEF8'))
$g.FillPolygon($brush,[Drawing.Point[]]@([Drawing.Point]::new(100,198),[Drawing.Point]::new(160,198),[Drawing.Point]::new(130,233)))
$brush.Dispose()
Save '04-함께-보면-좋은-글.png'
$fonts.Dispose()
