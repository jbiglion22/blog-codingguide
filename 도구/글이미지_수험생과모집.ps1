Add-Type -AssemblyName System.Drawing
$root=Split-Path $PSScriptRoot
$dir=Join-Path $root '문서/네이버-코딩가이드/20261128_09개/20261128_학생감소와-대입/images'
[void][IO.Directory]::CreateDirectory($dir)
$fc=[Drawing.Text.PrivateFontCollection]::new();$fc.AddFontFile('C:/Windows/Fonts/NotoSansKR-VF.ttf')
function New-Canvas($w,$h){$script:b=[Drawing.Bitmap]::new($w,$h);$script:g=[Drawing.Graphics]::FromImage($b);$g.SmoothingMode='AntiAlias';$g.TextRenderingHint='AntiAliasGridFit';$g.Clear([Drawing.ColorTranslator]::FromHtml('#F8F4EF'))}
function Text($s,$x,$y,$sz=40,$hex='#392637'){$f=[Drawing.Font]::new($fc.Families[0],$sz,[Drawing.FontStyle]::Regular,[Drawing.GraphicsUnit]::Pixel);$br=[Drawing.SolidBrush]::new([Drawing.ColorTranslator]::FromHtml($hex));$g.DrawString($s,$f,$br,[single]$x,[single]$y);$f.Dispose();$br.Dispose()}
function Rect($x,$y,$w,$h,$c){$br=[Drawing.SolidBrush]::new([Drawing.ColorTranslator]::FromHtml($c));$g.FillRectangle($br,[single]$x,[single]$y,[single]$w,[single]$h);$br.Dispose()}
function Line($x,$y,$xx,$yy,$c='#B8ACB3',$width=3){$p=[Drawing.Pen]::new([Drawing.ColorTranslator]::FromHtml($c),[single]$width);$g.DrawLine($p,[single]$x,[single]$y,[single]$xx,[single]$yy);$p.Dispose()}
function Save($n){$b.Save((Join-Path $dir $n),[Drawing.Imaging.ImageFormat]::Png);$g.Dispose();$b.Dispose()}
function Head($tag,$title){Text $tag 65 45 36 '#885873';Text $title 65 115 52}
$vals=@(605987,593527,594924,548734,493434,509821,508030,504588,522670,554174,551864)
New-Canvas 1080 1200;Head '수능 지원자' '줄기만 한 것은 아닙니다'
Text '2017~2027학년도 · 원서 지원 기준' 65 210 36
for($v=0;$v -le 70;$v+=10){$y=790-$v*7;Line 140 $y 1000 $y '#DDD3DA' 2;Text "$($v)만" 40 ($y-25) 36 '#6F6670'}
for($i=0;$i -lt $vals.Count;$i++){$x=150+82*$i;$y=790-$vals[$i]/10000*7;if($i -gt 0){Line ($x-82) $prev $x $y '#885873' 6};Rect ($x-7) ($y-7) 14 14 '#885873';$prev=$y}
foreach($i in @(0,4,8,10)){$x=150+82*$i;Text ([string](2017+$i)) ($x-45) 815 36}
Text '60.6만' 140 305 38 '#885873';Text '49.3만' 395 465 38 '#885873';Text '55.2만' 840 340 38 '#885873'
Line 65 910 1015 910 '#B8ACB3' 2
Text '실제 시험을 본 인원은 별도' 65 945 42
Text '2017학년도 552,297명' 65 1010 38
Text '2026학년도 493,896명' 65 1070 38
Save '02-수능지원자-추이.png'
New-Canvas 1080 1050;Head '2026 → 2027학년도' '재학생 감소를 메운 졸업생'
Text '수능 원서 지원자 구성의 증감 · 단위 명' 65 205 36
$rows=@(@('재학생',-16506,'#655B80'),@('졸업생',13784,'#BC746A'),@('검정고시 등',412,'#BC746A'))
$zero=565
Line $zero 310 $zero 780 '#9C909A' 3
for($i=0;$i -lt 3;$i++){$y=315+155*$i;Text $rows[$i][0] 65 $y 40;$v=[int]$rows[$i][1];$len=[Math]::Abs($v)/16506*330;if($v -lt 0){Rect ($zero-$len) ($y+65) $len 26 $rows[$i][2]}else{Rect $zero ($y+65) $len 26 $rows[$i][2]};$label=if($v -gt 0){'+'+$v.ToString('N0')}else{$v.ToString('N0')};Text $label 760 $y 45 $rows[$i][2]}
Line 65 800 1015 800 '#B8ACB3' 2
Text '전체 지원자 감소는 2,310명' 65 850 48
Text '554,174명 → 551,864명' 65 925 40
Save '03-지원자구성-증감.png'
New-Canvas 1080 1080;Head '대교협 시행계획 비교' '전체 모집과 정시는 다르게'
Text '2026 → 2027학년도 · 정원 내·외 포함' 65 205 36
Text '전체 모집' 65 320 42;Text '345,179 → 345,717명' 65 390 44;Text '+538명' 760 320 48 '#BC746A'
Line 65 495 1010 495 '#B8ACB3' 2
Text '수시' 65 545 42;Text '275,848 → 277,583명' 65 615 44;Text '+1,735명' 745 545 46 '#BC746A'
Text '정시' 65 755 42;Text '69,331 → 68,134명' 65 825 44;Text '−1,197명' 745 755 46 '#655B80'
Text '시행계획 공표값 · 최종 모집과 다를 수 있음' 65 985 36 '#6F6670'
Save '04-모집인원-변화.png'
New-Canvas 1080 1050;Head '2027학년도 시행계획' '지역마다 다른 수시·정시 비중'
Rect 65 220 22 22 '#885873';Text '수시' 105 205 36;Rect 285 220 22 22 '#D7A79A';Text '정시' 325 205 36
Text '수도권' 65 335 46;Text '전체 134,787명' 560 340 40
Rect 65 420 (950*88756/134787) 65 '#885873';Rect (65+950*88756/134787) 420 (950*46031/134787) 65 '#D7A79A'
Text '65.8%' 65 515 45 '#885873';Text '34.2%' 805 515 45 '#7B544E'
Text '비수도권' 65 650 46;Text '전체 210,930명' 560 655 40
Rect 65 735 (950*188827/210930) 65 '#885873';Rect (65+950*188827/210930) 735 (950*22103/210930) 65 '#D7A79A'
Text '89.5%' 65 825 45 '#885873';Text '10.5%' 805 825 45 '#7B544E'
Text '각 권역 합계를 100%로 표시 · 정원 내·외 포함' 65 965 36 '#6F6670'
Save '05-권역별-전형비중.png'
New-Canvas 1200 1120;Head '학생 감소와 지원 집중' '전체는 줄어도, 한 학과는 늘 수 있습니다'
Text '가상 사례 · 해당 학과 모집 인원은 동일' 65 210 36 '#6F6670'
Text '전체 지원자' 100 315 44;Text '특정 학과 지원자' 650 315 44
Text '−10%' 100 375 52 '#655B80';Text '+20%' 650 375 52 '#BC746A'
$base=825
foreach($v in @(0,500,1000)){$y=$base-$v*0.3;Line 145 $y 540 $y '#DDD3DA' 2;Text ([string]$v) 60 ($y-24) 38 '#6F6670'}
foreach($v in @(0,60,120)){$y=$base-$v*2.5;Line 715 $y 1110 $y '#DDD3DA' 2;Text ([string]$v) 640 ($y-24) 38 '#6F6670'}
Rect 205 525 100 300 '#B8ABB6';Rect 395 555 100 270 '#655B80'
Rect 775 575 100 250 '#D7C6C1';Rect 965 525 100 300 '#BC746A'
Text '1,000명' 175 470 44;Text '900명' 442 500 44
Text '100명' 762 520 44;Text '120명' 952 470 44
Text '이전' 213 850 44;Text '이후' 403 850 44;Text '이전' 783 850 44;Text '이후' 973 850 44
Line 600 315 600 910 '#DDD3DA' 2
Line 65 955 1135 955 '#B8ACB3' 2
Text '두 그래프는 세로축 눈금이 다릅니다' 65 980 44 '#6F6670'
Text '학과 지원 비중: 10% → 약 13.3%' 65 1040 44 '#885873'
Save '06-지원집중-가상사례.png'
New-Canvas 1600 200
Rect 0 0 1600 200 '#EFE7E7'
Rect 0 0 12 200 '#885873'
Line 72 47 147 47 '#885873' 3
Text 'CONTINUE READING' 72 65 23 '#885873'
Text '함께 보면 좋은 글' 375 57 62 '#392637'
Line 980 55 980 146 '#CEBFC5' 2
Text '입시 숫자의 의미를' 1030 62 29 '#6F6670'
Text '한 걸음 더 깊이' 1030 105 29 '#6F6670'
$g.DrawEllipse([Drawing.Pens]::Transparent,0,0,1,1)
$pen=[Drawing.Pen]::new([Drawing.ColorTranslator]::FromHtml('#885873'),2)
$g.DrawEllipse($pen,1450,63,74,74);$pen.Dispose()
Line 1487 80 1487 117 '#885873' 3;Line 1476 106 1487 117 '#885873' 3;Line 1498 106 1487 117 '#885873' 3
Save '07-함께-보면-좋은-글.png'
$fc.Dispose()


