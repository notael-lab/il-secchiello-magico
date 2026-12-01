<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE eagle SYSTEM "eagle.dtd">
<eagle version="9.6.2">
<drawing>
<settings><setting alwaysvectorfont="no"/><setting verticaltext="up"/></settings>
<grid distance="0.1" unitdist="inch" unit="inch" style="lines" multiple="1" display="no" altdistance="0.01" altunitdist="inch" altunit="inch"/>
<layers>
<layer number="1" name="Top" color="4" fill="1" visible="yes" active="yes"/>
<layer number="16" name="Bottom" color="1" fill="1" visible="yes" active="yes"/>
<layer number="17" name="Pads" color="2" fill="1" visible="yes" active="yes"/>
<layer number="18" name="Vias" color="2" fill="1" visible="yes" active="yes"/>
<layer number="19" name="Unrouted" color="6" fill="1" visible="yes" active="yes"/>
<layer number="20" name="Dimension" color="15" fill="1" visible="yes" active="yes"/>
<layer number="21" name="tPlace" color="7" fill="1" visible="yes" active="yes"/>
<layer number="22" name="bPlace" color="7" fill="1" visible="yes" active="yes"/>
<layer number="25" name="tNames" color="7" fill="1" visible="yes" active="yes"/>
<layer number="26" name="bNames" color="7" fill="1" visible="yes" active="yes"/>
<layer number="27" name="tValues" color="7" fill="1" visible="yes" active="yes"/>
<layer number="28" name="bValues" color="7" fill="1" visible="yes" active="yes"/>
<layer number="29" name="tStop" color="7" fill="1" visible="yes" active="yes"/>
<layer number="30" name="bStop" color="7" fill="1" visible="yes" active="yes"/>
<layer number="31" name="tCream" color="7" fill="1" visible="yes" active="yes"/>
<layer number="32" name="bCream" color="7" fill="1" visible="yes" active="yes"/>
<layer number="39" name="tKeepout" color="4" fill="1" visible="yes" active="yes"/>
<layer number="41" name="tRestrict" color="4" fill="1" visible="yes" active="yes"/>
<layer number="44" name="Drills" color="7" fill="1" visible="yes" active="yes"/>
<layer number="45" name="Holes" color="7" fill="1" visible="yes" active="yes"/>
<layer number="46" name="Milling" color="3" fill="1" visible="yes" active="yes"/>
<layer number="51" name="tDocu" color="7" fill="1" visible="yes" active="yes"/>
<layer number="52" name="bDocu" color="7" fill="1" visible="yes" active="yes"/>
<layer number="90" name="Modules" color="5" fill="1" visible="yes" active="yes"/>
<layer number="91" name="Nets" color="2" fill="1" visible="yes" active="yes"/>
<layer number="92" name="Busses" color="1" fill="1" visible="yes" active="yes"/>
<layer number="93" name="Pins" color="2" fill="1" visible="yes" active="yes"/>
<layer number="94" name="Symbols" color="4" fill="1" visible="yes" active="yes"/>
<layer number="95" name="Names" color="7" fill="1" visible="yes" active="yes"/>
<layer number="96" name="Values" color="7" fill="1" visible="yes" active="yes"/>
<layer number="97" name="Info" color="7" fill="1" visible="yes" active="yes"/>
<layer number="98" name="Guide" color="6" fill="1" visible="yes" active="yes"/>
</layers>
<schematic xreflabel="%F%N/%S.%C%R" xrefpart="/%S.%C%R">
<description>STM32 I2S AUDIO DAC - EN 50155 - schema elettrico</description>
<libraries>
<library name="rail_audio">
<description>Libreria generata per il progetto. Footprint PRELIMINARI: sostituirli con quelli validati della libreria aziendale Altium.</description>
<packages>
<package name="TB2_5.08">
<description>TB2_5.08</description>
<pad name="1" x="0" y="0" drill="1.3" diameter="2.6" shape="square"/>
<pad name="2" x="5.08" y="0" drill="1.3" diameter="2.6" shape="round"/>
<wire x1="-3.54" y1="-4" x2="8.62" y2="-4" width="0.127" layer="21"/>
<wire x1="-3.54" y1="4" x2="8.62" y2="4" width="0.127" layer="21"/>
<text x="0" y="2" size="1" layer="25">&gt;NAME</text>
<text x="0" y="-3" size="1" layer="27">&gt;VALUE</text>
</package>
<package name="MH_3.2_PE">
<description>Foro di fissaggio M3 metallizzato, collegato a PE (cassa)</description>
<pad name="1" x="0" y="0" drill="3.2" diameter="6.5" shape="round"/>
<text x="0" y="2" size="1" layer="25">&gt;NAME</text>
<text x="0" y="-3" size="1" layer="27">&gt;VALUE</text>
</package>
<package name="FUSE2410">
<description>Chip FUSE2410</description>
<smd name="1" x="-2.65" y="0" dx="2" dy="2.9" layer="1" roundness="0"/>
<smd name="2" x="2.65" y="0" dx="2" dy="2.9" layer="1" roundness="0"/>
<wire x1="-2.5" y1="1.6" x2="2.5" y2="1.6" width="0.127" layer="21"/>
<wire x1="-2.5" y1="-1.6" x2="2.5" y2="-1.6" width="0.127" layer="21"/>
<text x="0" y="2" size="1" layer="25">&gt;NAME</text>
<text x="0" y="-3" size="1" layer="27">&gt;VALUE</text>
</package>
<package name="SMC">
<description>Chip SMC</description>
<smd name="1" x="-3.4" y="0" dx="2.5" dy="3.3" layer="1" roundness="0"/>
<smd name="2" x="3.4" y="0" dx="2.5" dy="3.3" layer="1" roundness="0"/>
<wire x1="-3.6" y1="3.2" x2="3.6" y2="3.2" width="0.127" layer="21"/>
<wire x1="-3.6" y1="-3.2" x2="3.6" y2="-3.2" width="0.127" layer="21"/>
<wire x1="-3.6" y1="-3.2" x2="-3.6" y2="3.2" width="0.127" layer="21"/>
<text x="0" y="2" size="1" layer="25">&gt;NAME</text>
<text x="0" y="-3" size="1" layer="27">&gt;VALUE</text>
</package>
<package name="SMA">
<description>Chip SMA</description>
<smd name="1" x="-2" y="0" dx="2.5" dy="1.7" layer="1" roundness="0"/>
<smd name="2" x="2" y="0" dx="2.5" dy="1.7" layer="1" roundness="0"/>
<wire x1="-2.3" y1="1.5" x2="2.3" y2="1.5" width="0.127" layer="21"/>
<wire x1="-2.3" y1="-1.5" x2="2.3" y2="-1.5" width="0.127" layer="21"/>
<wire x1="-2.3" y1="-1.5" x2="-2.3" y2="1.5" width="0.127" layer="21"/>
<text x="0" y="2" size="1" layer="25">&gt;NAME</text>
<text x="0" y="-3" size="1" layer="27">&gt;VALUE</text>
</package>
<package name="C1210">
<description>Chip C1210</description>
<smd name="1" x="-1.45" y="0" dx="1.15" dy="2.7" layer="1" roundness="0"/>
<smd name="2" x="1.45" y="0" dx="1.15" dy="2.7" layer="1" roundness="0"/>
<wire x1="-1" y1="1.55" x2="1" y2="1.55" width="0.127" layer="21"/>
<wire x1="-1" y1="-1.55" x2="1" y2="-1.55" width="0.127" layer="21"/>
<text x="0" y="2" size="1" layer="25">&gt;NAME</text>
<text x="0" y="-3" size="1" layer="27">&gt;VALUE</text>
</package>
<package name="CMC_SMD_4">
<description>Induttanza modo comune SMD 4 pad (corpo circa 10x9 mm)</description>
<smd name="1" x="-4.3" y="2.5" dx="2.2" dy="1.8" layer="1" roundness="0"/>
<smd name="2" x="-4.3" y="-2.5" dx="2.2" dy="1.8" layer="1" roundness="0"/>
<smd name="3" x="4.3" y="-2.5" dx="2.2" dy="1.8" layer="1" roundness="0"/>
<smd name="4" x="4.3" y="2.5" dx="2.2" dy="1.8" layer="1" roundness="0"/>
<text x="0" y="2" size="1" layer="25">&gt;NAME</text>
<text x="0" y="-3" size="1" layer="27">&gt;VALUE</text>
</package>
<package name="CAP_SMD_10X10">
<description>Chip CAP_SMD_10X10</description>
<smd name="1" x="-4" y="0" dx="4" dy="1.6" layer="1" roundness="0"/>
<smd name="2" x="4" y="0" dx="4" dy="1.6" layer="1" roundness="0"/>
<wire x1="-5.3" y1="5.3" x2="5.3" y2="5.3" width="0.127" layer="21"/>
<wire x1="-5.3" y1="-5.3" x2="5.3" y2="-5.3" width="0.127" layer="21"/>
<text x="0" y="2" size="1" layer="25">&gt;NAME</text>
<text x="0" y="-3" size="1" layer="27">&gt;VALUE</text>
</package>
<package name="R0805">
<description>Chip R0805</description>
<smd name="1" x="-0.95" y="0" dx="1" dy="1.45" layer="1" roundness="0"/>
<smd name="2" x="0.95" y="0" dx="1" dy="1.45" layer="1" roundness="0"/>
<wire x1="-0.5" y1="0.85" x2="0.5" y2="0.85" width="0.127" layer="21"/>
<wire x1="-0.5" y1="-0.85" x2="0.5" y2="-0.85" width="0.127" layer="21"/>
<text x="0" y="2" size="1" layer="25">&gt;NAME</text>
<text x="0" y="-3" size="1" layer="27">&gt;VALUE</text>
</package>
<package name="LED0805">
<description>Chip LED0805</description>
<smd name="1" x="-0.95" y="0" dx="1" dy="1.45" layer="1" roundness="0"/>
<smd name="2" x="0.95" y="0" dx="1" dy="1.45" layer="1" roundness="0"/>
<wire x1="-0.5" y1="0.85" x2="0.5" y2="0.85" width="0.127" layer="21"/>
<wire x1="-0.5" y1="-0.85" x2="0.5" y2="-0.85" width="0.127" layer="21"/>
<wire x1="-0.5" y1="-0.85" x2="-0.5" y2="0.85" width="0.127" layer="21"/>
<text x="0" y="2" size="1" layer="25">&gt;NAME</text>
<text x="0" y="-3" size="1" layer="27">&gt;VALUE</text>
</package>
<package name="DIP24_MOD">
<description>Modulo DC/DC DIP-24 (2.0 x 1.0 in), file 15.24 mm</description>
<pad name="1" x="-13.97" y="-7.62" drill="1" diameter="1.8" shape="square"/>
<pad name="2" x="-11.43" y="-7.62" drill="1" diameter="1.8" shape="round"/>
<pad name="3" x="-8.89" y="-7.62" drill="1" diameter="1.8" shape="round"/>
<pad name="14" x="11.43" y="7.62" drill="1" diameter="1.8" shape="round"/>
<pad name="16" x="6.35" y="7.62" drill="1" diameter="1.8" shape="round"/>
<pad name="22" x="-8.89" y="7.62" drill="1" diameter="1.8" shape="round"/>
<pad name="23" x="-11.43" y="7.62" drill="1" diameter="1.8" shape="round"/>
<wire x1="-16" y1="-12.7" x2="16" y2="-12.7" width="0.127" layer="21"/>
<wire x1="16" y1="-12.7" x2="16" y2="12.7" width="0.127" layer="21"/>
<wire x1="16" y1="12.7" x2="-16" y2="12.7" width="0.127" layer="21"/>
<wire x1="-16" y1="12.7" x2="-16" y2="-12.7" width="0.127" layer="21"/>
<text x="0" y="2" size="1" layer="25">&gt;NAME</text>
<text x="0" y="-3" size="1" layer="27">&gt;VALUE</text>
</package>
<package name="C1206">
<description>Chip C1206</description>
<smd name="1" x="-1.45" y="0" dx="1.15" dy="1.8" layer="1" roundness="0"/>
<smd name="2" x="1.45" y="0" dx="1.15" dy="1.8" layer="1" roundness="0"/>
<wire x1="-1" y1="1.1" x2="1" y2="1.1" width="0.127" layer="21"/>
<wire x1="-1" y1="-1.1" x2="1" y2="-1.1" width="0.127" layer="21"/>
<text x="0" y="2" size="1" layer="25">&gt;NAME</text>
<text x="0" y="-3" size="1" layer="27">&gt;VALUE</text>
</package>
<package name="CAP_DISC_7.5">
<description>Condensatore ceramico a disco THT, passo 7.5 mm (Y2)</description>
<pad name="1" x="-3.75" y="0" drill="0.9" diameter="1.8" shape="round"/>
<pad name="2" x="3.75" y="0" drill="0.9" diameter="1.8" shape="round"/>
<wire x1="-5" y1="-2.5" x2="5" y2="-2.5" width="0.127" layer="21"/>
<wire x1="-5" y1="2.5" x2="5" y2="2.5" width="0.127" layer="21"/>
<text x="0" y="2" size="1" layer="25">&gt;NAME</text>
<text x="0" y="-3" size="1" layer="27">&gt;VALUE</text>
</package>
<package name="R2512">
<description>Chip R2512</description>
<smd name="1" x="-3.05" y="0" dx="1.4" dy="3.4" layer="1" roundness="0"/>
<smd name="2" x="3.05" y="0" dx="1.4" dy="3.4" layer="1" roundness="0"/>
<wire x1="-2" y1="1.8" x2="2" y2="1.8" width="0.127" layer="21"/>
<wire x1="-2" y1="-1.8" x2="2" y2="-1.8" width="0.127" layer="21"/>
<text x="0" y="2" size="1" layer="25">&gt;NAME</text>
<text x="0" y="-3" size="1" layer="27">&gt;VALUE</text>
</package>
<package name="C0805">
<description>Chip C0805</description>
<smd name="1" x="-0.95" y="0" dx="1" dy="1.45" layer="1" roundness="0"/>
<smd name="2" x="0.95" y="0" dx="1" dy="1.45" layer="1" roundness="0"/>
<wire x1="-0.5" y1="0.85" x2="0.5" y2="0.85" width="0.127" layer="21"/>
<wire x1="-0.5" y1="-0.85" x2="0.5" y2="-0.85" width="0.127" layer="21"/>
<text x="0" y="2" size="1" layer="25">&gt;NAME</text>
<text x="0" y="-3" size="1" layer="27">&gt;VALUE</text>
</package>
<package name="SOT23-5">
<description>SOT23-5</description>
<smd name="1" x="-0.95" y="-1.3" dx="0.6" dy="1.1" layer="1" roundness="0"/>
<smd name="2" x="0" y="-1.3" dx="0.6" dy="1.1" layer="1" roundness="0"/>
<smd name="3" x="0.95" y="-1.3" dx="0.6" dy="1.1" layer="1" roundness="0"/>
<smd name="4" x="0.95" y="1.3" dx="0.6" dy="1.1" layer="1" roundness="0"/>
<smd name="5" x="-0.95" y="1.3" dx="0.6" dy="1.1" layer="1" roundness="0"/>
<wire x1="-1.45" y1="-0.7" x2="1.45" y2="-0.7" width="0.127" layer="21"/>
<wire x1="-1.45" y1="0.7" x2="1.45" y2="0.7" width="0.127" layer="21"/>
<text x="0" y="2" size="1" layer="25">&gt;NAME</text>
<text x="0" y="-3" size="1" layer="27">&gt;VALUE</text>
</package>
<package name="R0603">
<description>Chip R0603</description>
<smd name="1" x="-0.8" y="0" dx="0.9" dy="0.95" layer="1" roundness="0"/>
<smd name="2" x="0.8" y="0" dx="0.9" dy="0.95" layer="1" roundness="0"/>
<wire x1="-0.4" y1="0.6" x2="0.4" y2="0.6" width="0.127" layer="21"/>
<wire x1="-0.4" y1="-0.6" x2="0.4" y2="-0.6" width="0.127" layer="21"/>
<text x="0" y="2" size="1" layer="25">&gt;NAME</text>
<text x="0" y="-3" size="1" layer="27">&gt;VALUE</text>
</package>
<package name="FB0603">
<description>Chip FB0603</description>
<smd name="1" x="-0.8" y="0" dx="0.9" dy="0.95" layer="1" roundness="0"/>
<smd name="2" x="0.8" y="0" dx="0.9" dy="0.95" layer="1" roundness="0"/>
<wire x1="-0.4" y1="0.6" x2="0.4" y2="0.6" width="0.127" layer="21"/>
<wire x1="-0.4" y1="-0.6" x2="0.4" y2="-0.6" width="0.127" layer="21"/>
<text x="0" y="2" size="1" layer="25">&gt;NAME</text>
<text x="0" y="-3" size="1" layer="27">&gt;VALUE</text>
</package>
<package name="C0603">
<description>Chip C0603</description>
<smd name="1" x="-0.8" y="0" dx="0.9" dy="0.95" layer="1" roundness="0"/>
<smd name="2" x="0.8" y="0" dx="0.9" dy="0.95" layer="1" roundness="0"/>
<wire x1="-0.4" y1="0.6" x2="0.4" y2="0.6" width="0.127" layer="21"/>
<wire x1="-0.4" y1="-0.6" x2="0.4" y2="-0.6" width="0.127" layer="21"/>
<text x="0" y="2" size="1" layer="25">&gt;NAME</text>
<text x="0" y="-3" size="1" layer="27">&gt;VALUE</text>
</package>
<package name="TP_1.5">
<description>Test point SMD diametro 1.5 mm</description>
<smd name="1" x="0" y="0" dx="1.5" dy="1.5" layer="1" roundness="100"/>
<text x="0" y="2" size="1" layer="25">&gt;NAME</text>
<text x="0" y="-3" size="1" layer="27">&gt;VALUE</text>
</package>
<package name="LQFP64_10X10">
<description>LQFP64_10X10</description>
<smd name="1" x="-5.7" y="3.75" dx="1.5" dy="0.3" layer="1" roundness="0"/>
<smd name="17" x="-3.75" y="-5.7" dx="0.3" dy="1.5" layer="1" roundness="0"/>
<smd name="33" x="5.7" y="-3.75" dx="1.5" dy="0.3" layer="1" roundness="0"/>
<smd name="49" x="3.75" y="5.7" dx="0.3" dy="1.5" layer="1" roundness="0"/>
<smd name="2" x="-5.7" y="3.25" dx="1.5" dy="0.3" layer="1" roundness="0"/>
<smd name="18" x="-3.25" y="-5.7" dx="0.3" dy="1.5" layer="1" roundness="0"/>
<smd name="34" x="5.7" y="-3.25" dx="1.5" dy="0.3" layer="1" roundness="0"/>
<smd name="50" x="3.25" y="5.7" dx="0.3" dy="1.5" layer="1" roundness="0"/>
<smd name="3" x="-5.7" y="2.75" dx="1.5" dy="0.3" layer="1" roundness="0"/>
<smd name="19" x="-2.75" y="-5.7" dx="0.3" dy="1.5" layer="1" roundness="0"/>
<smd name="35" x="5.7" y="-2.75" dx="1.5" dy="0.3" layer="1" roundness="0"/>
<smd name="51" x="2.75" y="5.7" dx="0.3" dy="1.5" layer="1" roundness="0"/>
<smd name="4" x="-5.7" y="2.25" dx="1.5" dy="0.3" layer="1" roundness="0"/>
<smd name="20" x="-2.25" y="-5.7" dx="0.3" dy="1.5" layer="1" roundness="0"/>
<smd name="36" x="5.7" y="-2.25" dx="1.5" dy="0.3" layer="1" roundness="0"/>
<smd name="52" x="2.25" y="5.7" dx="0.3" dy="1.5" layer="1" roundness="0"/>
<smd name="5" x="-5.7" y="1.75" dx="1.5" dy="0.3" layer="1" roundness="0"/>
<smd name="21" x="-1.75" y="-5.7" dx="0.3" dy="1.5" layer="1" roundness="0"/>
<smd name="37" x="5.7" y="-1.75" dx="1.5" dy="0.3" layer="1" roundness="0"/>
<smd name="53" x="1.75" y="5.7" dx="0.3" dy="1.5" layer="1" roundness="0"/>
<smd name="6" x="-5.7" y="1.25" dx="1.5" dy="0.3" layer="1" roundness="0"/>
<smd name="22" x="-1.25" y="-5.7" dx="0.3" dy="1.5" layer="1" roundness="0"/>
<smd name="38" x="5.7" y="-1.25" dx="1.5" dy="0.3" layer="1" roundness="0"/>
<smd name="54" x="1.25" y="5.7" dx="0.3" dy="1.5" layer="1" roundness="0"/>
<smd name="7" x="-5.7" y="0.75" dx="1.5" dy="0.3" layer="1" roundness="0"/>
<smd name="23" x="-0.75" y="-5.7" dx="0.3" dy="1.5" layer="1" roundness="0"/>
<smd name="39" x="5.7" y="-0.75" dx="1.5" dy="0.3" layer="1" roundness="0"/>
<smd name="55" x="0.75" y="5.7" dx="0.3" dy="1.5" layer="1" roundness="0"/>
<smd name="8" x="-5.7" y="0.25" dx="1.5" dy="0.3" layer="1" roundness="0"/>
<smd name="24" x="-0.25" y="-5.7" dx="0.3" dy="1.5" layer="1" roundness="0"/>
<smd name="40" x="5.7" y="-0.25" dx="1.5" dy="0.3" layer="1" roundness="0"/>
<smd name="56" x="0.25" y="5.7" dx="0.3" dy="1.5" layer="1" roundness="0"/>
<smd name="9" x="-5.7" y="-0.25" dx="1.5" dy="0.3" layer="1" roundness="0"/>
<smd name="25" x="0.25" y="-5.7" dx="0.3" dy="1.5" layer="1" roundness="0"/>
<smd name="41" x="5.7" y="0.25" dx="1.5" dy="0.3" layer="1" roundness="0"/>
<smd name="57" x="-0.25" y="5.7" dx="0.3" dy="1.5" layer="1" roundness="0"/>
<smd name="10" x="-5.7" y="-0.75" dx="1.5" dy="0.3" layer="1" roundness="0"/>
<smd name="26" x="0.75" y="-5.7" dx="0.3" dy="1.5" layer="1" roundness="0"/>
<smd name="42" x="5.7" y="0.75" dx="1.5" dy="0.3" layer="1" roundness="0"/>
<smd name="58" x="-0.75" y="5.7" dx="0.3" dy="1.5" layer="1" roundness="0"/>
<smd name="11" x="-5.7" y="-1.25" dx="1.5" dy="0.3" layer="1" roundness="0"/>
<smd name="27" x="1.25" y="-5.7" dx="0.3" dy="1.5" layer="1" roundness="0"/>
<smd name="43" x="5.7" y="1.25" dx="1.5" dy="0.3" layer="1" roundness="0"/>
<smd name="59" x="-1.25" y="5.7" dx="0.3" dy="1.5" layer="1" roundness="0"/>
<smd name="12" x="-5.7" y="-1.75" dx="1.5" dy="0.3" layer="1" roundness="0"/>
<smd name="28" x="1.75" y="-5.7" dx="0.3" dy="1.5" layer="1" roundness="0"/>
<smd name="44" x="5.7" y="1.75" dx="1.5" dy="0.3" layer="1" roundness="0"/>
<smd name="60" x="-1.75" y="5.7" dx="0.3" dy="1.5" layer="1" roundness="0"/>
<smd name="13" x="-5.7" y="-2.25" dx="1.5" dy="0.3" layer="1" roundness="0"/>
<smd name="29" x="2.25" y="-5.7" dx="0.3" dy="1.5" layer="1" roundness="0"/>
<smd name="45" x="5.7" y="2.25" dx="1.5" dy="0.3" layer="1" roundness="0"/>
<smd name="61" x="-2.25" y="5.7" dx="0.3" dy="1.5" layer="1" roundness="0"/>
<smd name="14" x="-5.7" y="-2.75" dx="1.5" dy="0.3" layer="1" roundness="0"/>
<smd name="30" x="2.75" y="-5.7" dx="0.3" dy="1.5" layer="1" roundness="0"/>
<smd name="46" x="5.7" y="2.75" dx="1.5" dy="0.3" layer="1" roundness="0"/>
<smd name="62" x="-2.75" y="5.7" dx="0.3" dy="1.5" layer="1" roundness="0"/>
<smd name="15" x="-5.7" y="-3.25" dx="1.5" dy="0.3" layer="1" roundness="0"/>
<smd name="31" x="3.25" y="-5.7" dx="0.3" dy="1.5" layer="1" roundness="0"/>
<smd name="47" x="5.7" y="3.25" dx="1.5" dy="0.3" layer="1" roundness="0"/>
<smd name="63" x="-3.25" y="5.7" dx="0.3" dy="1.5" layer="1" roundness="0"/>
<smd name="16" x="-5.7" y="-3.75" dx="1.5" dy="0.3" layer="1" roundness="0"/>
<smd name="32" x="3.75" y="-5.7" dx="0.3" dy="1.5" layer="1" roundness="0"/>
<smd name="48" x="5.7" y="3.75" dx="1.5" dy="0.3" layer="1" roundness="0"/>
<smd name="64" x="-3.75" y="5.7" dx="0.3" dy="1.5" layer="1" roundness="0"/>
<wire x1="-5" y1="-5" x2="5" y2="-5" width="0.127" layer="21"/>
<wire x1="5" y1="-5" x2="5" y2="5" width="0.127" layer="21"/>
<wire x1="5" y1="5" x2="-5" y2="5" width="0.127" layer="21"/>
<wire x1="-5" y1="5" x2="-5" y2="-5" width="0.127" layer="21"/>
<text x="0" y="2" size="1" layer="25">&gt;NAME</text>
<text x="0" y="-3" size="1" layer="27">&gt;VALUE</text>
</package>
<package name="XTAL3225">
<description>Quarzo SMD 3.2x2.5 mm 4 pad</description>
<smd name="1" x="-1.1" y="-0.8" dx="1.4" dy="1.15" layer="1" roundness="0"/>
<smd name="2" x="1.1" y="-0.8" dx="1.4" dy="1.15" layer="1" roundness="0"/>
<smd name="3" x="1.1" y="0.8" dx="1.4" dy="1.15" layer="1" roundness="0"/>
<smd name="4" x="-1.1" y="0.8" dx="1.4" dy="1.15" layer="1" roundness="0"/>
<text x="0" y="2" size="1" layer="25">&gt;NAME</text>
<text x="0" y="-3" size="1" layer="27">&gt;VALUE</text>
</package>
<package name="SWD_2X5_1.27">
<description>Header 2x5 passo 1.27 mm SMD (Cortex Debug)</description>
<smd name="1" x="-1.95" y="2.54" dx="2.4" dy="0.76" layer="1" roundness="0"/>
<smd name="2" x="1.95" y="2.54" dx="2.4" dy="0.76" layer="1" roundness="0"/>
<smd name="3" x="-1.95" y="1.27" dx="2.4" dy="0.76" layer="1" roundness="0"/>
<smd name="4" x="1.95" y="1.27" dx="2.4" dy="0.76" layer="1" roundness="0"/>
<smd name="5" x="-1.95" y="0" dx="2.4" dy="0.76" layer="1" roundness="0"/>
<smd name="6" x="1.95" y="0" dx="2.4" dy="0.76" layer="1" roundness="0"/>
<smd name="7" x="-1.95" y="-1.27" dx="2.4" dy="0.76" layer="1" roundness="0"/>
<smd name="8" x="1.95" y="-1.27" dx="2.4" dy="0.76" layer="1" roundness="0"/>
<smd name="9" x="-1.95" y="-2.54" dx="2.4" dy="0.76" layer="1" roundness="0"/>
<smd name="10" x="1.95" y="-2.54" dx="2.4" dy="0.76" layer="1" roundness="0"/>
<text x="0" y="2" size="1" layer="25">&gt;NAME</text>
<text x="0" y="-3" size="1" layer="27">&gt;VALUE</text>
</package>
<package name="TSSOP20">
<description>TSSOP20</description>
<smd name="1" x="-2.9" y="2.925" dx="1.5" dy="0.4" layer="1" roundness="0"/>
<smd name="20" x="2.9" y="2.925" dx="1.5" dy="0.4" layer="1" roundness="0"/>
<smd name="2" x="-2.9" y="2.275" dx="1.5" dy="0.4" layer="1" roundness="0"/>
<smd name="19" x="2.9" y="2.275" dx="1.5" dy="0.4" layer="1" roundness="0"/>
<smd name="3" x="-2.9" y="1.625" dx="1.5" dy="0.4" layer="1" roundness="0"/>
<smd name="18" x="2.9" y="1.625" dx="1.5" dy="0.4" layer="1" roundness="0"/>
<smd name="4" x="-2.9" y="0.975" dx="1.5" dy="0.4" layer="1" roundness="0"/>
<smd name="17" x="2.9" y="0.975" dx="1.5" dy="0.4" layer="1" roundness="0"/>
<smd name="5" x="-2.9" y="0.325" dx="1.5" dy="0.4" layer="1" roundness="0"/>
<smd name="16" x="2.9" y="0.325" dx="1.5" dy="0.4" layer="1" roundness="0"/>
<smd name="6" x="-2.9" y="-0.325" dx="1.5" dy="0.4" layer="1" roundness="0"/>
<smd name="15" x="2.9" y="-0.325" dx="1.5" dy="0.4" layer="1" roundness="0"/>
<smd name="7" x="-2.9" y="-0.975" dx="1.5" dy="0.4" layer="1" roundness="0"/>
<smd name="14" x="2.9" y="-0.975" dx="1.5" dy="0.4" layer="1" roundness="0"/>
<smd name="8" x="-2.9" y="-1.625" dx="1.5" dy="0.4" layer="1" roundness="0"/>
<smd name="13" x="2.9" y="-1.625" dx="1.5" dy="0.4" layer="1" roundness="0"/>
<smd name="9" x="-2.9" y="-2.275" dx="1.5" dy="0.4" layer="1" roundness="0"/>
<smd name="12" x="2.9" y="-2.275" dx="1.5" dy="0.4" layer="1" roundness="0"/>
<smd name="10" x="-2.9" y="-2.925" dx="1.5" dy="0.4" layer="1" roundness="0"/>
<smd name="11" x="2.9" y="-2.925" dx="1.5" dy="0.4" layer="1" roundness="0"/>
<wire x1="-2.2" y1="-3.25" x2="2.2" y2="-3.25" width="0.127" layer="21"/>
<wire x1="2.2" y1="-3.25" x2="2.2" y2="3.25" width="0.127" layer="21"/>
<wire x1="2.2" y1="3.25" x2="-2.2" y2="3.25" width="0.127" layer="21"/>
<wire x1="-2.2" y1="3.25" x2="-2.2" y2="-3.25" width="0.127" layer="21"/>
<text x="0" y="2" size="1" layer="25">&gt;NAME</text>
<text x="0" y="-3" size="1" layer="27">&gt;VALUE</text>
</package>
<package name="SOD323">
<description>Chip SOD323</description>
<smd name="1" x="-1.15" y="0" dx="0.6" dy="0.5" layer="1" roundness="0"/>
<smd name="2" x="1.15" y="0" dx="0.6" dy="0.5" layer="1" roundness="0"/>
<wire x1="-0.9" y1="0.7" x2="0.9" y2="0.7" width="0.127" layer="21"/>
<wire x1="-0.9" y1="-0.7" x2="0.9" y2="-0.7" width="0.127" layer="21"/>
<wire x1="-0.9" y1="-0.7" x2="-0.9" y2="0.7" width="0.127" layer="21"/>
<text x="0" y="2" size="1" layer="25">&gt;NAME</text>
<text x="0" y="-3" size="1" layer="27">&gt;VALUE</text>
</package>
<package name="TB3_3.81">
<description>TB3_3.81</description>
<pad name="1" x="0" y="0" drill="1.2" diameter="2" shape="square"/>
<pad name="2" x="3.81" y="0" drill="1.2" diameter="2" shape="round"/>
<pad name="3" x="7.62" y="0" drill="1.2" diameter="2" shape="round"/>
<wire x1="-2.905" y1="-4" x2="10.525" y2="-4" width="0.127" layer="21"/>
<wire x1="-2.905" y1="4" x2="10.525" y2="4" width="0.127" layer="21"/>
<text x="0" y="2" size="1" layer="25">&gt;NAME</text>
<text x="0" y="-3" size="1" layer="27">&gt;VALUE</text>
</package>
<package name="USB_B_THT">
<description>Connettore USB tipo B femmina THT (verificare su datasheet)</description>
<pad name="1" x="1.25" y="0" drill="0.92" diameter="1.6" shape="square"/>
<pad name="2" x="-1.25" y="0" drill="0.92" diameter="1.6" shape="round"/>
<pad name="3" x="-1.25" y="2" drill="0.92" diameter="1.6" shape="round"/>
<pad name="4" x="1.25" y="2" drill="0.92" diameter="1.6" shape="round"/>
<pad name="5" x="-6.02" y="4.71" drill="2.3" diameter="3.3" shape="round"/>
<pad name="6" x="6.02" y="4.71" drill="2.3" diameter="3.3" shape="round"/>
<text x="0" y="2" size="1" layer="25">&gt;NAME</text>
<text x="0" y="-3" size="1" layer="27">&gt;VALUE</text>
</package>
<package name="SOT23-6">
<description>SOT23-6</description>
<smd name="1" x="-0.95" y="-1.3" dx="0.6" dy="1.1" layer="1" roundness="0"/>
<smd name="2" x="0" y="-1.3" dx="0.6" dy="1.1" layer="1" roundness="0"/>
<smd name="3" x="0.95" y="-1.3" dx="0.6" dy="1.1" layer="1" roundness="0"/>
<smd name="4" x="0.95" y="1.3" dx="0.6" dy="1.1" layer="1" roundness="0"/>
<smd name="5" x="0" y="1.3" dx="0.6" dy="1.1" layer="1" roundness="0"/>
<smd name="6" x="-0.95" y="1.3" dx="0.6" dy="1.1" layer="1" roundness="0"/>
<wire x1="-1.45" y1="-0.7" x2="1.45" y2="-0.7" width="0.127" layer="21"/>
<wire x1="-1.45" y1="0.7" x2="1.45" y2="0.7" width="0.127" layer="21"/>
<text x="0" y="2" size="1" layer="25">&gt;NAME</text>
<text x="0" y="-3" size="1" layer="27">&gt;VALUE</text>
</package>
<package name="CMC_0805_4">
<description>Induttanza modo comune USB 0805 4 pad</description>
<smd name="1" x="-0.9" y="0.45" dx="0.7" dy="0.4" layer="1" roundness="0"/>
<smd name="2" x="-0.9" y="-0.45" dx="0.7" dy="0.4" layer="1" roundness="0"/>
<smd name="3" x="0.9" y="-0.45" dx="0.7" dy="0.4" layer="1" roundness="0"/>
<smd name="4" x="0.9" y="0.45" dx="0.7" dy="0.4" layer="1" roundness="0"/>
<text x="0" y="2" size="1" layer="25">&gt;NAME</text>
<text x="0" y="-3" size="1" layer="27">&gt;VALUE</text>
</package>
<package name="R1206">
<description>Chip R1206</description>
<smd name="1" x="-1.45" y="0" dx="1.15" dy="1.8" layer="1" roundness="0"/>
<smd name="2" x="1.45" y="0" dx="1.15" dy="1.8" layer="1" roundness="0"/>
<wire x1="-1" y1="1.1" x2="1" y2="1.1" width="0.127" layer="21"/>
<wire x1="-1" y1="-1.1" x2="1" y2="-1.1" width="0.127" layer="21"/>
<text x="0" y="2" size="1" layer="25">&gt;NAME</text>
<text x="0" y="-3" size="1" layer="27">&gt;VALUE</text>
</package>
<package name="C1812">
<description>Chip C1812</description>
<smd name="1" x="-2.1" y="0" dx="1.3" dy="3.4" layer="1" roundness="0"/>
<smd name="2" x="2.1" y="0" dx="1.3" dy="3.4" layer="1" roundness="0"/>
<wire x1="-1.6" y1="1.9" x2="1.6" y2="1.9" width="0.127" layer="21"/>
<wire x1="-1.6" y1="-1.9" x2="1.6" y2="-1.9" width="0.127" layer="21"/>
<text x="0" y="2" size="1" layer="25">&gt;NAME</text>
<text x="0" y="-3" size="1" layer="27">&gt;VALUE</text>
</package>
</packages><symbols>
<symbol name="CONN_PWR">
<wire x1="-5.08" y1="-5.08" x2="5.08" y2="-5.08" width="0.4064" layer="94"/>
<wire x1="5.08" y1="-5.08" x2="5.08" y2="5.08" width="0.4064" layer="94"/>
<wire x1="5.08" y1="5.08" x2="-5.08" y2="5.08" width="0.4064" layer="94"/>
<wire x1="-5.08" y1="5.08" x2="-5.08" y2="-5.08" width="0.4064" layer="94"/>
<text x="-5.08" y="6.08" size="1.778" layer="95">&gt;NAME</text>
<text x="-5.08" y="-7.88" size="1.778" layer="96">&gt;VALUE</text>
<pin name="+VIN" x="7.62" y="2.54" visible="both" length="short" direction="pas" rot="R180"/>
<pin name="-VIN" x="7.62" y="0" visible="both" length="short" direction="pas" rot="R180"/>
</symbol>
<symbol name="MH">
<circle x="0" y="1.27" radius="1.27" width="0.254" layer="94"/>
<circle x="0" y="1.27" radius="0.5" width="0.254" layer="94"/>
<text x="2" y="1" size="1.778" layer="95">&gt;NAME</text>
<text x="2" y="-1" size="1.778" layer="96">&gt;VALUE</text>
<pin name="PE" x="0" y="-2.54" visible="off" length="short" direction="pas" rot="R90"/>
</symbol>
<symbol name="FUSE">
<wire x1="-2.54" y1="-0.762" x2="2.54" y2="-0.762" width="0.254" layer="94"/>
<wire x1="2.54" y1="-0.762" x2="2.54" y2="0.762" width="0.254" layer="94"/>
<wire x1="2.54" y1="0.762" x2="-2.54" y2="0.762" width="0.254" layer="94"/>
<wire x1="-2.54" y1="0.762" x2="-2.54" y2="-0.762" width="0.254" layer="94"/>
<wire x1="-2.54" y1="0" x2="2.54" y2="0" width="0.1524" layer="94"/>
<text x="-2.54" y="1.6" size="1.778" layer="95">&gt;NAME</text>
<text x="-2.54" y="-3.2" size="1.778" layer="96">&gt;VALUE</text>
<pin name="1" x="-5.08" y="0" visible="off" length="short" direction="pas" rot="R0"/>
<pin name="2" x="5.08" y="0" visible="off" length="short" direction="pas" rot="R180"/>
</symbol>
<symbol name="TVSB">
<wire x1="-2.54" y1="0" x2="-2.286" y2="0" width="0.1524" layer="94"/>
<wire x1="2.286" y1="0" x2="2.54" y2="0" width="0.1524" layer="94"/>
<wire x1="0" y1="-1.27" x2="0" y2="1.27" width="0.254" layer="94"/>
<wire x1="0" y1="1.27" x2="0.508" y2="1.778" width="0.254" layer="94"/>
<wire x1="0" y1="-1.27" x2="-0.508" y2="-1.778" width="0.254" layer="94"/>
<polygon width="0.1524" layer="94"><vertex x="-2.286" y="1.27"/><vertex x="-2.286" y="-1.27"/><vertex x="0" y="0"/></polygon>
<polygon width="0.1524" layer="94"><vertex x="2.286" y="1.27"/><vertex x="2.286" y="-1.27"/><vertex x="0" y="0"/></polygon>
<text x="-2.54" y="1.6" size="1.778" layer="95">&gt;NAME</text>
<text x="-2.54" y="-3.2" size="1.778" layer="96">&gt;VALUE</text>
<pin name="1" x="-5.08" y="0" visible="off" length="short" direction="pas" rot="R0"/>
<pin name="2" x="5.08" y="0" visible="off" length="short" direction="pas" rot="R180"/>
</symbol>
<symbol name="SCHOTTKY">
<wire x1="-2.54" y1="0" x2="-1.27" y2="0" width="0.1524" layer="94"/>
<wire x1="1.27" y1="0" x2="2.54" y2="0" width="0.1524" layer="94"/>
<wire x1="1.27" y1="-1.27" x2="1.27" y2="1.27" width="0.254" layer="94"/>
<wire x1="1.27" y1="1.27" x2="1.778" y2="1.27" width="0.254" layer="94"/>
<wire x1="1.778" y1="1.27" x2="1.778" y2="0.762" width="0.254" layer="94"/>
<wire x1="1.27" y1="-1.27" x2="0.762" y2="-1.27" width="0.254" layer="94"/>
<wire x1="0.762" y1="-1.27" x2="0.762" y2="-0.762" width="0.254" layer="94"/>
<polygon width="0.1524" layer="94"><vertex x="-1.27" y="1.27"/><vertex x="-1.27" y="-1.27"/><vertex x="1.27" y="0"/></polygon>
<text x="-2.54" y="1.6" size="1.778" layer="95">&gt;NAME</text>
<text x="-2.54" y="-3.2" size="1.778" layer="96">&gt;VALUE</text>
<pin name="A" x="-5.08" y="0" visible="off" length="short" direction="pas" rot="R0"/>
<pin name="K" x="5.08" y="0" visible="off" length="short" direction="pas" rot="R180"/>
</symbol>
<symbol name="C">
<wire x1="-2.54" y1="0" x2="-0.508" y2="0" width="0.1524" layer="94"/>
<wire x1="0.508" y1="0" x2="2.54" y2="0" width="0.1524" layer="94"/>
<wire x1="-0.508" y1="-1.778" x2="-0.508" y2="1.778" width="0.4064" layer="94"/>
<wire x1="0.508" y1="-1.778" x2="0.508" y2="1.778" width="0.4064" layer="94"/>
<text x="-2.54" y="1.6" size="1.778" layer="95">&gt;NAME</text>
<text x="-2.54" y="-3.2" size="1.778" layer="96">&gt;VALUE</text>
<pin name="1" x="-5.08" y="0" visible="off" length="short" direction="pas" rot="R0"/>
<pin name="2" x="5.08" y="0" visible="off" length="short" direction="pas" rot="R180"/>
</symbol>
<symbol name="CMC">
<wire x1="-7.62" y1="2.54" x2="-5.08" y2="2.54" width="0.1524" layer="94"/>
<wire x1="5.08" y1="2.54" x2="7.62" y2="2.54" width="0.1524" layer="94"/>
<wire x1="-5.08" y1="2.54" x2="-4.445" y2="3.44" width="0.254" layer="94"/>
<wire x1="-4.445" y1="3.44" x2="-2.54" y2="2.54" width="0.254" layer="94"/>
<wire x1="-2.54" y1="2.54" x2="-1.905" y2="3.44" width="0.254" layer="94"/>
<wire x1="-1.905" y1="3.44" x2="0" y2="2.54" width="0.254" layer="94"/>
<wire x1="0" y1="2.54" x2="0.635" y2="3.44" width="0.254" layer="94"/>
<wire x1="0.635" y1="3.44" x2="2.54" y2="2.54" width="0.254" layer="94"/>
<wire x1="2.54" y1="2.54" x2="3.175" y2="3.44" width="0.254" layer="94"/>
<wire x1="3.175" y1="3.44" x2="5.08" y2="2.54" width="0.254" layer="94"/>
<wire x1="-7.62" y1="-2.54" x2="-5.08" y2="-2.54" width="0.1524" layer="94"/>
<wire x1="5.08" y1="-2.54" x2="7.62" y2="-2.54" width="0.1524" layer="94"/>
<wire x1="-5.08" y1="-2.54" x2="-4.445" y2="-3.44" width="0.254" layer="94"/>
<wire x1="-4.445" y1="-3.44" x2="-2.54" y2="-2.54" width="0.254" layer="94"/>
<wire x1="-2.54" y1="-2.54" x2="-1.905" y2="-3.44" width="0.254" layer="94"/>
<wire x1="-1.905" y1="-3.44" x2="0" y2="-2.54" width="0.254" layer="94"/>
<wire x1="0" y1="-2.54" x2="0.635" y2="-3.44" width="0.254" layer="94"/>
<wire x1="0.635" y1="-3.44" x2="2.54" y2="-2.54" width="0.254" layer="94"/>
<wire x1="2.54" y1="-2.54" x2="3.175" y2="-3.44" width="0.254" layer="94"/>
<wire x1="3.175" y1="-3.44" x2="5.08" y2="-2.54" width="0.254" layer="94"/>
<wire x1="-5.08" y1="0.3" x2="5.08" y2="0.3" width="0.254" layer="94"/>
<wire x1="-5.08" y1="-0.3" x2="5.08" y2="-0.3" width="0.254" layer="94"/>
<circle x="-6.096" y="4.064" radius="0.3" width="0" layer="94"/>
<circle x="-6.096" y="-1.016" radius="0.3" width="0" layer="94"/>
<text x="-7.62" y="6.604" size="1.778" layer="95">&gt;NAME</text>
<text x="-7.62" y="-8.128" size="1.778" layer="96">&gt;VALUE</text>
<pin name="1" x="-10.16" y="2.54" visible="both" length="short" direction="pas" rot="R0"/>
<pin name="2" x="-10.16" y="-2.54" visible="both" length="short" direction="pas" rot="R0"/>
<pin name="4" x="10.16" y="2.54" visible="both" length="short" direction="pas" rot="R180"/>
<pin name="3" x="10.16" y="-2.54" visible="both" length="short" direction="pas" rot="R180"/>
</symbol>
<symbol name="CP">
<wire x1="-2.54" y1="0" x2="-0.508" y2="0" width="0.1524" layer="94"/>
<wire x1="0.508" y1="0" x2="2.54" y2="0" width="0.1524" layer="94"/>
<wire x1="-0.508" y1="-1.778" x2="-0.508" y2="1.778" width="0.4064" layer="94"/>
<rectangle x1="0.508" y1="-1.778" x2="1.016" y2="1.778" layer="94"/>
<text x="-2.3" y="1" size="1.27" layer="94">+</text>
<text x="-2.54" y="1.6" size="1.778" layer="95">&gt;NAME</text>
<text x="-2.54" y="-3.2" size="1.778" layer="96">&gt;VALUE</text>
<pin name="1" x="-5.08" y="0" visible="off" length="short" direction="pas" rot="R0"/>
<pin name="2" x="5.08" y="0" visible="off" length="short" direction="pas" rot="R180"/>
</symbol>
<symbol name="R">
<wire x1="-2.54" y1="-0.889" x2="2.54" y2="-0.889" width="0.254" layer="94"/>
<wire x1="2.54" y1="-0.889" x2="2.54" y2="0.889" width="0.254" layer="94"/>
<wire x1="2.54" y1="0.889" x2="-2.54" y2="0.889" width="0.254" layer="94"/>
<wire x1="-2.54" y1="0.889" x2="-2.54" y2="-0.889" width="0.254" layer="94"/>
<text x="-2.54" y="1.6" size="1.778" layer="95">&gt;NAME</text>
<text x="-2.54" y="-3.2" size="1.778" layer="96">&gt;VALUE</text>
<pin name="1" x="-5.08" y="0" visible="off" length="short" direction="pas" rot="R0"/>
<pin name="2" x="5.08" y="0" visible="off" length="short" direction="pas" rot="R180"/>
</symbol>
<symbol name="LED">
<wire x1="-2.54" y1="0" x2="-1.27" y2="0" width="0.1524" layer="94"/>
<wire x1="1.27" y1="0" x2="2.54" y2="0" width="0.1524" layer="94"/>
<wire x1="1.27" y1="-1.27" x2="1.27" y2="1.27" width="0.254" layer="94"/>
<wire x1="-0.254" y1="1.524" x2="0.762" y2="2.794" width="0.1524" layer="94"/>
<wire x1="0.762" y1="1.524" x2="1.778" y2="2.794" width="0.1524" layer="94"/>
<polygon width="0.1524" layer="94"><vertex x="-1.27" y="1.27"/><vertex x="-1.27" y="-1.27"/><vertex x="1.27" y="0"/></polygon>
<polygon width="0.1524" layer="94"><vertex x="0.762" y="2.794"/><vertex x="0.25" y="2.55"/><vertex x="0.55" y="2.25"/></polygon>
<polygon width="0.1524" layer="94"><vertex x="1.778" y="2.794"/><vertex x="1.266" y="2.55"/><vertex x="1.566" y="2.25"/></polygon>
<text x="-2.54" y="1.6" size="1.778" layer="95">&gt;NAME</text>
<text x="-2.54" y="-3.2" size="1.778" layer="96">&gt;VALUE</text>
<pin name="A" x="-5.08" y="0" visible="off" length="short" direction="pas" rot="R0"/>
<pin name="K" x="5.08" y="0" visible="off" length="short" direction="pas" rot="R180"/>
</symbol>
<symbol name="TEN8WI">
<wire x1="-12.7" y1="-10.16" x2="12.7" y2="-10.16" width="0.4064" layer="94"/>
<wire x1="12.7" y1="-10.16" x2="12.7" y2="10.16" width="0.4064" layer="94"/>
<wire x1="12.7" y1="10.16" x2="-12.7" y2="10.16" width="0.4064" layer="94"/>
<wire x1="-12.7" y1="10.16" x2="-12.7" y2="-10.16" width="0.4064" layer="94"/>
<text x="-12.7" y="11.16" size="1.778" layer="95">&gt;NAME</text>
<text x="-12.7" y="-12.96" size="1.778" layer="96">&gt;VALUE</text>
<pin name="+VIN@22" x="-17.78" y="7.62" visible="both" length="middle" direction="pwr" rot="R0"/>
<pin name="+VIN@23" x="-17.78" y="5.08" visible="both" length="middle" direction="pwr" rot="R0"/>
<pin name="ON/OFF" x="-17.78" y="0" visible="both" length="middle" direction="in" rot="R0"/>
<pin name="-VIN@2" x="-17.78" y="-5.08" visible="both" length="middle" direction="pwr" rot="R0"/>
<pin name="-VIN@3" x="-17.78" y="-7.62" visible="both" length="middle" direction="pwr" rot="R0"/>
<pin name="+VOUT" x="17.78" y="7.62" visible="both" length="middle" direction="pwr" rot="R180"/>
<pin name="-VOUT" x="17.78" y="-7.62" visible="both" length="middle" direction="pwr" rot="R180"/>
</symbol>
<symbol name="TVSU">
<wire x1="-2.54" y1="0" x2="-1.27" y2="0" width="0.1524" layer="94"/>
<wire x1="1.27" y1="0" x2="2.54" y2="0" width="0.1524" layer="94"/>
<wire x1="1.27" y1="-1.27" x2="1.27" y2="1.27" width="0.254" layer="94"/>
<wire x1="1.27" y1="1.27" x2="1.778" y2="1.778" width="0.254" layer="94"/>
<wire x1="1.27" y1="-1.27" x2="0.762" y2="-1.778" width="0.254" layer="94"/>
<polygon width="0.1524" layer="94"><vertex x="-1.27" y="1.27"/><vertex x="-1.27" y="-1.27"/><vertex x="1.27" y="0"/></polygon>
<text x="-2.54" y="1.6" size="1.778" layer="95">&gt;NAME</text>
<text x="-2.54" y="-3.2" size="1.778" layer="96">&gt;VALUE</text>
<pin name="A" x="-5.08" y="0" visible="off" length="short" direction="pas" rot="R0"/>
<pin name="K" x="5.08" y="0" visible="off" length="short" direction="pas" rot="R180"/>
</symbol>
<symbol name="TLV755">
<wire x1="-7.62" y1="-5.08" x2="7.62" y2="-5.08" width="0.4064" layer="94"/>
<wire x1="7.62" y1="-5.08" x2="7.62" y2="5.08" width="0.4064" layer="94"/>
<wire x1="7.62" y1="5.08" x2="-7.62" y2="5.08" width="0.4064" layer="94"/>
<wire x1="-7.62" y1="5.08" x2="-7.62" y2="-5.08" width="0.4064" layer="94"/>
<text x="-7.62" y="6.08" size="1.778" layer="95">&gt;NAME</text>
<text x="-7.62" y="-7.88" size="1.778" layer="96">&gt;VALUE</text>
<pin name="IN" x="-12.7" y="2.54" visible="both" length="middle" direction="pwr" rot="R0"/>
<pin name="EN" x="-12.7" y="0" visible="both" length="middle" direction="in" rot="R0"/>
<pin name="GND" x="-12.7" y="-2.54" visible="both" length="middle" direction="pwr" rot="R0"/>
<pin name="OUT" x="12.7" y="2.54" visible="both" length="middle" direction="pwr" rot="R180"/>
<pin name="NC" x="12.7" y="0" visible="both" length="middle" direction="nc" rot="R180"/>
</symbol>
<symbol name="FB">
<rectangle x1="-2.54" y1="-0.762" x2="2.54" y2="0.762" layer="94"/>
<text x="-2.54" y="1.6" size="1.778" layer="95">&gt;NAME</text>
<text x="-2.54" y="-3.2" size="1.778" layer="96">&gt;VALUE</text>
<pin name="1" x="-5.08" y="0" visible="off" length="short" direction="pas" rot="R0"/>
<pin name="2" x="5.08" y="0" visible="off" length="short" direction="pas" rot="R180"/>
</symbol>
<symbol name="TP">
<circle x="0" y="0.762" radius="0.762" width="0.254" layer="94"/>
<text x="1.524" y="0.5" size="1.778" layer="95">&gt;NAME</text>
<text x="1.524" y="-1.5" size="1.778" layer="96">&gt;VALUE</text>
<pin name="TP" x="0" y="-2.54" visible="off" length="short" direction="pas" rot="R90"/>
</symbol>
<symbol name="STM32F103RC">
<wire x1="-17.78" y1="-45.72" x2="17.78" y2="-45.72" width="0.4064" layer="94"/>
<wire x1="17.78" y1="-45.72" x2="17.78" y2="45.72" width="0.4064" layer="94"/>
<wire x1="17.78" y1="45.72" x2="-17.78" y2="45.72" width="0.4064" layer="94"/>
<wire x1="-17.78" y1="45.72" x2="-17.78" y2="-45.72" width="0.4064" layer="94"/>
<text x="-17.78" y="46.72" size="1.778" layer="95">&gt;NAME</text>
<text x="-17.78" y="-48.52" size="1.778" layer="96">&gt;VALUE</text>
<pin name="VBAT" x="-22.86" y="43.18" visible="both" length="middle" direction="pwr" rot="R0"/>
<pin name="VDD@1" x="-22.86" y="40.64" visible="both" length="middle" direction="pwr" rot="R0"/>
<pin name="VDD@2" x="-22.86" y="38.1" visible="both" length="middle" direction="pwr" rot="R0"/>
<pin name="VDD@3" x="-22.86" y="35.56" visible="both" length="middle" direction="pwr" rot="R0"/>
<pin name="VDD@4" x="-22.86" y="33.02" visible="both" length="middle" direction="pwr" rot="R0"/>
<pin name="VDDA" x="-22.86" y="30.48" visible="both" length="middle" direction="pwr" rot="R0"/>
<pin name="NRST" x="-22.86" y="25.4" visible="both" length="middle" direction="io" rot="R0"/>
<pin name="BOOT0" x="-22.86" y="22.86" visible="both" length="middle" direction="in" rot="R0"/>
<pin name="PD0-OSC_IN" x="-22.86" y="20.32" visible="both" length="middle" direction="in" rot="R0"/>
<pin name="PD1-OSC_OUT" x="-22.86" y="17.78" visible="both" length="middle" direction="out" rot="R0"/>
<pin name="PC0" x="-22.86" y="12.7" visible="both" length="middle" direction="io" rot="R0"/>
<pin name="PC1" x="-22.86" y="10.16" visible="both" length="middle" direction="io" rot="R0"/>
<pin name="PC2" x="-22.86" y="7.62" visible="both" length="middle" direction="io" rot="R0"/>
<pin name="PC3" x="-22.86" y="5.08" visible="both" length="middle" direction="io" rot="R0"/>
<pin name="PC4" x="-22.86" y="2.54" visible="both" length="middle" direction="io" rot="R0"/>
<pin name="PC5" x="-22.86" y="0" visible="both" length="middle" direction="io" rot="R0"/>
<pin name="PC6" x="-22.86" y="-2.54" visible="both" length="middle" direction="io" rot="R0"/>
<pin name="PC7" x="-22.86" y="-5.08" visible="both" length="middle" direction="io" rot="R0"/>
<pin name="PC8" x="-22.86" y="-7.62" visible="both" length="middle" direction="io" rot="R0"/>
<pin name="PC9" x="-22.86" y="-10.16" visible="both" length="middle" direction="io" rot="R0"/>
<pin name="PC10" x="-22.86" y="-12.7" visible="both" length="middle" direction="io" rot="R0"/>
<pin name="PC11" x="-22.86" y="-15.24" visible="both" length="middle" direction="io" rot="R0"/>
<pin name="PC12" x="-22.86" y="-17.78" visible="both" length="middle" direction="io" rot="R0"/>
<pin name="PC13" x="-22.86" y="-20.32" visible="both" length="middle" direction="io" rot="R0"/>
<pin name="PC14-OSC32_IN" x="-22.86" y="-22.86" visible="both" length="middle" direction="io" rot="R0"/>
<pin name="PC15-OSC32_OUT" x="-22.86" y="-25.4" visible="both" length="middle" direction="io" rot="R0"/>
<pin name="PD2" x="-22.86" y="-27.94" visible="both" length="middle" direction="io" rot="R0"/>
<pin name="VSSA" x="-22.86" y="-33.02" visible="both" length="middle" direction="pwr" rot="R0"/>
<pin name="VSS@1" x="-22.86" y="-35.56" visible="both" length="middle" direction="pwr" rot="R0"/>
<pin name="VSS@2" x="-22.86" y="-38.1" visible="both" length="middle" direction="pwr" rot="R0"/>
<pin name="VSS@3" x="-22.86" y="-40.64" visible="both" length="middle" direction="pwr" rot="R0"/>
<pin name="VSS@4" x="-22.86" y="-43.18" visible="both" length="middle" direction="pwr" rot="R0"/>
<pin name="PA0-WKUP" x="22.86" y="43.18" visible="both" length="middle" direction="io" rot="R180"/>
<pin name="PA1" x="22.86" y="40.64" visible="both" length="middle" direction="io" rot="R180"/>
<pin name="PA2" x="22.86" y="38.1" visible="both" length="middle" direction="io" rot="R180"/>
<pin name="PA3" x="22.86" y="35.56" visible="both" length="middle" direction="io" rot="R180"/>
<pin name="PA4" x="22.86" y="33.02" visible="both" length="middle" direction="io" rot="R180"/>
<pin name="PA5" x="22.86" y="30.48" visible="both" length="middle" direction="io" rot="R180"/>
<pin name="PA6" x="22.86" y="27.94" visible="both" length="middle" direction="io" rot="R180"/>
<pin name="PA7" x="22.86" y="25.4" visible="both" length="middle" direction="io" rot="R180"/>
<pin name="PA8" x="22.86" y="22.86" visible="both" length="middle" direction="io" rot="R180"/>
<pin name="PA9" x="22.86" y="20.32" visible="both" length="middle" direction="io" rot="R180"/>
<pin name="PA10" x="22.86" y="17.78" visible="both" length="middle" direction="io" rot="R180"/>
<pin name="PA11-USBDM" x="22.86" y="15.24" visible="both" length="middle" direction="io" rot="R180"/>
<pin name="PA12-USBDP" x="22.86" y="12.7" visible="both" length="middle" direction="io" rot="R180"/>
<pin name="PA13-SWDIO" x="22.86" y="10.16" visible="both" length="middle" direction="io" rot="R180"/>
<pin name="PA14-SWCLK" x="22.86" y="7.62" visible="both" length="middle" direction="io" rot="R180"/>
<pin name="PA15" x="22.86" y="5.08" visible="both" length="middle" direction="io" rot="R180"/>
<pin name="PB0" x="22.86" y="0" visible="both" length="middle" direction="io" rot="R180"/>
<pin name="PB1" x="22.86" y="-2.54" visible="both" length="middle" direction="io" rot="R180"/>
<pin name="PB2-BOOT1" x="22.86" y="-5.08" visible="both" length="middle" direction="io" rot="R180"/>
<pin name="PB3-SWO" x="22.86" y="-7.62" visible="both" length="middle" direction="io" rot="R180"/>
<pin name="PB4" x="22.86" y="-10.16" visible="both" length="middle" direction="io" rot="R180"/>
<pin name="PB5" x="22.86" y="-12.7" visible="both" length="middle" direction="io" rot="R180"/>
<pin name="PB6" x="22.86" y="-15.24" visible="both" length="middle" direction="io" rot="R180"/>
<pin name="PB7" x="22.86" y="-17.78" visible="both" length="middle" direction="io" rot="R180"/>
<pin name="PB8" x="22.86" y="-20.32" visible="both" length="middle" direction="io" rot="R180"/>
<pin name="PB9" x="22.86" y="-22.86" visible="both" length="middle" direction="io" rot="R180"/>
<pin name="PB10" x="22.86" y="-25.4" visible="both" length="middle" direction="io" rot="R180"/>
<pin name="PB11" x="22.86" y="-27.94" visible="both" length="middle" direction="io" rot="R180"/>
<pin name="PB12-I2S2_WS" x="22.86" y="-30.48" visible="both" length="middle" direction="io" rot="R180"/>
<pin name="PB13-I2S2_CK" x="22.86" y="-33.02" visible="both" length="middle" direction="io" rot="R180"/>
<pin name="PB14" x="22.86" y="-35.56" visible="both" length="middle" direction="io" rot="R180"/>
<pin name="PB15-I2S2_SD" x="22.86" y="-38.1" visible="both" length="middle" direction="io" rot="R180"/>
</symbol>
<symbol name="XTAL4">
<wire x1="-5.08" y1="0" x2="-1.27" y2="0" width="0.1524" layer="94"/>
<wire x1="1.27" y1="0" x2="5.08" y2="0" width="0.1524" layer="94"/>
<wire x1="-1.27" y1="-1.524" x2="-1.27" y2="1.524" width="0.254" layer="94"/>
<wire x1="1.27" y1="-1.524" x2="1.27" y2="1.524" width="0.254" layer="94"/>
<wire x1="-0.762" y1="-1.778" x2="0.762" y2="-1.778" width="0.254" layer="94"/>
<wire x1="0.762" y1="-1.778" x2="0.762" y2="1.778" width="0.254" layer="94"/>
<wire x1="0.762" y1="1.778" x2="-0.762" y2="1.778" width="0.254" layer="94"/>
<wire x1="-0.762" y1="1.778" x2="-0.762" y2="-1.778" width="0.254" layer="94"/>
<wire x1="-2.54" y1="-5.08" x2="-2.54" y2="-2.794" width="0.1524" layer="94"/>
<wire x1="2.54" y1="-5.08" x2="2.54" y2="-2.794" width="0.1524" layer="94"/>
<wire x1="-2.54" y1="-2.794" x2="2.54" y2="-2.794" width="0.1524" layer="94"/>
<text x="-7.62" y="2.5" size="1.778" layer="95">&gt;NAME</text>
<text x="3.81" y="-6.35" size="1.778" layer="96">&gt;VALUE</text>
<pin name="1" x="-7.62" y="0" visible="off" length="short" direction="pas" rot="R0"/>
<pin name="3" x="7.62" y="0" visible="off" length="short" direction="pas" rot="R180"/>
<pin name="GND@2" x="-2.54" y="-7.62" visible="off" length="short" direction="pas" rot="R90"/>
<pin name="GND@4" x="2.54" y="-7.62" visible="off" length="short" direction="pas" rot="R90"/>
</symbol>
<symbol name="CONN_SWD">
<wire x1="-7.62" y1="-7.62" x2="7.62" y2="-7.62" width="0.4064" layer="94"/>
<wire x1="7.62" y1="-7.62" x2="7.62" y2="7.62" width="0.4064" layer="94"/>
<wire x1="7.62" y1="7.62" x2="-7.62" y2="7.62" width="0.4064" layer="94"/>
<wire x1="-7.62" y1="7.62" x2="-7.62" y2="-7.62" width="0.4064" layer="94"/>
<text x="-7.62" y="8.62" size="1.778" layer="95">&gt;NAME</text>
<text x="-7.62" y="-10.42" size="1.778" layer="96">&gt;VALUE</text>
<pin name="VTREF" x="-10.16" y="5.08" visible="both" length="short" direction="pas" rot="R0"/>
<pin name="GND@3" x="-10.16" y="2.54" visible="both" length="short" direction="pas" rot="R0"/>
<pin name="GND@5" x="-10.16" y="0" visible="both" length="short" direction="pas" rot="R0"/>
<pin name="KEY" x="-10.16" y="-2.54" visible="both" length="short" direction="nc" rot="R0"/>
<pin name="GNDDET" x="-10.16" y="-5.08" visible="both" length="short" direction="pas" rot="R0"/>
<pin name="SWDIO" x="10.16" y="5.08" visible="both" length="short" direction="pas" rot="R180"/>
<pin name="SWCLK" x="10.16" y="2.54" visible="both" length="short" direction="pas" rot="R180"/>
<pin name="SWO" x="10.16" y="0" visible="both" length="short" direction="pas" rot="R180"/>
<pin name="NC" x="10.16" y="-2.54" visible="both" length="short" direction="nc" rot="R180"/>
<pin name="NRST" x="10.16" y="-5.08" visible="both" length="short" direction="pas" rot="R180"/>
</symbol>
<symbol name="PCM5102A">
<wire x1="-12.7" y1="-22.86" x2="12.7" y2="-22.86" width="0.4064" layer="94"/>
<wire x1="12.7" y1="-22.86" x2="12.7" y2="22.86" width="0.4064" layer="94"/>
<wire x1="12.7" y1="22.86" x2="-12.7" y2="22.86" width="0.4064" layer="94"/>
<wire x1="-12.7" y1="22.86" x2="-12.7" y2="-22.86" width="0.4064" layer="94"/>
<text x="-12.7" y="23.86" size="1.778" layer="95">&gt;NAME</text>
<text x="-12.7" y="-25.66" size="1.778" layer="96">&gt;VALUE</text>
<pin name="DVDD" x="-17.78" y="20.32" visible="both" length="middle" direction="pwr" rot="R0"/>
<pin name="AVDD" x="-17.78" y="17.78" visible="both" length="middle" direction="pwr" rot="R0"/>
<pin name="CPVDD" x="-17.78" y="15.24" visible="both" length="middle" direction="pwr" rot="R0"/>
<pin name="SCK" x="-17.78" y="10.16" visible="both" length="middle" direction="in" rot="R0"/>
<pin name="BCK" x="-17.78" y="7.62" visible="both" length="middle" direction="in" rot="R0"/>
<pin name="LRCK" x="-17.78" y="5.08" visible="both" length="middle" direction="in" rot="R0"/>
<pin name="DIN" x="-17.78" y="2.54" visible="both" length="middle" direction="in" rot="R0"/>
<pin name="XSMT" x="-17.78" y="-2.54" visible="both" length="middle" direction="in" rot="R0"/>
<pin name="FMT" x="-17.78" y="-5.08" visible="both" length="middle" direction="in" rot="R0"/>
<pin name="FLT" x="-17.78" y="-7.62" visible="both" length="middle" direction="in" rot="R0"/>
<pin name="DEMP" x="-17.78" y="-10.16" visible="both" length="middle" direction="in" rot="R0"/>
<pin name="DGND" x="-17.78" y="-15.24" visible="both" length="middle" direction="pwr" rot="R0"/>
<pin name="AGND" x="-17.78" y="-17.78" visible="both" length="middle" direction="pwr" rot="R0"/>
<pin name="CPGND" x="-17.78" y="-20.32" visible="both" length="middle" direction="pwr" rot="R0"/>
<pin name="OUTL" x="17.78" y="20.32" visible="both" length="middle" direction="out" rot="R180"/>
<pin name="OUTR" x="17.78" y="17.78" visible="both" length="middle" direction="out" rot="R180"/>
<pin name="CAPP" x="17.78" y="12.7" visible="both" length="middle" direction="pas" rot="R180"/>
<pin name="CAPM" x="17.78" y="10.16" visible="both" length="middle" direction="pas" rot="R180"/>
<pin name="VNEG" x="17.78" y="7.62" visible="both" length="middle" direction="pas" rot="R180"/>
<pin name="LDOO" x="17.78" y="2.54" visible="both" length="middle" direction="pas" rot="R180"/>
</symbol>
<symbol name="CONN_AUDIO">
<wire x1="-5.08" y1="-5.08" x2="5.08" y2="-5.08" width="0.4064" layer="94"/>
<wire x1="5.08" y1="-5.08" x2="5.08" y2="5.08" width="0.4064" layer="94"/>
<wire x1="5.08" y1="5.08" x2="-5.08" y2="5.08" width="0.4064" layer="94"/>
<wire x1="-5.08" y1="5.08" x2="-5.08" y2="-5.08" width="0.4064" layer="94"/>
<text x="-5.08" y="6.08" size="1.778" layer="95">&gt;NAME</text>
<text x="-5.08" y="-7.88" size="1.778" layer="96">&gt;VALUE</text>
<pin name="L" x="-7.62" y="2.54" visible="both" length="short" direction="pas" rot="R0"/>
<pin name="GND" x="-7.62" y="0" visible="both" length="short" direction="pas" rot="R0"/>
<pin name="R" x="-7.62" y="-2.54" visible="both" length="short" direction="pas" rot="R0"/>
</symbol>
<symbol name="CONN_USBB">
<wire x1="-7.62" y1="-10.16" x2="7.62" y2="-10.16" width="0.4064" layer="94"/>
<wire x1="7.62" y1="-10.16" x2="7.62" y2="10.16" width="0.4064" layer="94"/>
<wire x1="7.62" y1="10.16" x2="-7.62" y2="10.16" width="0.4064" layer="94"/>
<wire x1="-7.62" y1="10.16" x2="-7.62" y2="-10.16" width="0.4064" layer="94"/>
<text x="-7.62" y="11.16" size="1.778" layer="95">&gt;NAME</text>
<text x="-7.62" y="-12.96" size="1.778" layer="96">&gt;VALUE</text>
<pin name="VBUS" x="10.16" y="7.62" visible="both" length="short" direction="pas" rot="R180"/>
<pin name="D-" x="10.16" y="5.08" visible="both" length="short" direction="pas" rot="R180"/>
<pin name="D+" x="10.16" y="2.54" visible="both" length="short" direction="pas" rot="R180"/>
<pin name="GND" x="10.16" y="0" visible="both" length="short" direction="pas" rot="R180"/>
<pin name="SHIELD@5" x="10.16" y="-5.08" visible="both" length="short" direction="pas" rot="R180"/>
<pin name="SHIELD@6" x="10.16" y="-7.62" visible="both" length="short" direction="pas" rot="R180"/>
</symbol>
<symbol name="USBLC6">
<wire x1="-7.62" y1="-5.08" x2="7.62" y2="-5.08" width="0.4064" layer="94"/>
<wire x1="7.62" y1="-5.08" x2="7.62" y2="5.08" width="0.4064" layer="94"/>
<wire x1="7.62" y1="5.08" x2="-7.62" y2="5.08" width="0.4064" layer="94"/>
<wire x1="-7.62" y1="5.08" x2="-7.62" y2="-5.08" width="0.4064" layer="94"/>
<text x="-7.62" y="6.08" size="1.778" layer="95">&gt;NAME</text>
<text x="-7.62" y="-7.88" size="1.778" layer="96">&gt;VALUE</text>
<pin name="I/O1@1" x="-12.7" y="2.54" visible="both" length="middle" direction="io" rot="R0"/>
<pin name="I/O2@3" x="-12.7" y="0" visible="both" length="middle" direction="io" rot="R0"/>
<pin name="GND" x="-12.7" y="-2.54" visible="both" length="middle" direction="pwr" rot="R0"/>
<pin name="I/O1@6" x="12.7" y="2.54" visible="both" length="middle" direction="io" rot="R180"/>
<pin name="I/O2@4" x="12.7" y="0" visible="both" length="middle" direction="io" rot="R180"/>
<pin name="VBUS" x="12.7" y="-2.54" visible="both" length="middle" direction="pwr" rot="R180"/>
</symbol>
</symbols><devicesets>
<deviceset name="CMC_CMC_0805_4" prefix="L" uservalue="yes">
<gates><gate name="G$1" symbol="CMC" x="0" y="0"/></gates>
<devices><device name="" package="CMC_0805_4"><connects>
<connect gate="G$1" pin="1" pad="1"/>
<connect gate="G$1" pin="2" pad="2"/>
<connect gate="G$1" pin="4" pad="4"/>
<connect gate="G$1" pin="3" pad="3"/>
</connects><technologies><technology name=""/></technologies></device></devices>
</deviceset>
<deviceset name="CMC_CMC_SMD_4" prefix="L" uservalue="yes">
<gates><gate name="G$1" symbol="CMC" x="0" y="0"/></gates>
<devices><device name="" package="CMC_SMD_4"><connects>
<connect gate="G$1" pin="1" pad="1"/>
<connect gate="G$1" pin="2" pad="2"/>
<connect gate="G$1" pin="4" pad="4"/>
<connect gate="G$1" pin="3" pad="3"/>
</connects><technologies><technology name=""/></technologies></device></devices>
</deviceset>
<deviceset name="CONN_AUDIO_TB3_3_81" prefix="J" uservalue="yes">
<gates><gate name="G$1" symbol="CONN_AUDIO" x="0" y="0"/></gates>
<devices><device name="" package="TB3_3.81"><connects>
<connect gate="G$1" pin="L" pad="1"/>
<connect gate="G$1" pin="GND" pad="2"/>
<connect gate="G$1" pin="R" pad="3"/>
</connects><technologies><technology name=""/></technologies></device></devices>
</deviceset>
<deviceset name="CONN_PWR_TB2_5_08" prefix="J" uservalue="yes">
<gates><gate name="G$1" symbol="CONN_PWR" x="0" y="0"/></gates>
<devices><device name="" package="TB2_5.08"><connects>
<connect gate="G$1" pin="+VIN" pad="1"/>
<connect gate="G$1" pin="-VIN" pad="2"/>
</connects><technologies><technology name=""/></technologies></device></devices>
</deviceset>
<deviceset name="CONN_SWD_SWD_2X5_1_27" prefix="J" uservalue="yes">
<gates><gate name="G$1" symbol="CONN_SWD" x="0" y="0"/></gates>
<devices><device name="" package="SWD_2X5_1.27"><connects>
<connect gate="G$1" pin="VTREF" pad="1"/>
<connect gate="G$1" pin="GND@3" pad="3"/>
<connect gate="G$1" pin="GND@5" pad="5"/>
<connect gate="G$1" pin="KEY" pad="7"/>
<connect gate="G$1" pin="GNDDET" pad="9"/>
<connect gate="G$1" pin="SWDIO" pad="2"/>
<connect gate="G$1" pin="SWCLK" pad="4"/>
<connect gate="G$1" pin="SWO" pad="6"/>
<connect gate="G$1" pin="NC" pad="8"/>
<connect gate="G$1" pin="NRST" pad="10"/>
</connects><technologies><technology name=""/></technologies></device></devices>
</deviceset>
<deviceset name="CONN_USBB_USB_B_THT" prefix="J" uservalue="yes">
<gates><gate name="G$1" symbol="CONN_USBB" x="0" y="0"/></gates>
<devices><device name="" package="USB_B_THT"><connects>
<connect gate="G$1" pin="VBUS" pad="1"/>
<connect gate="G$1" pin="D-" pad="2"/>
<connect gate="G$1" pin="D+" pad="3"/>
<connect gate="G$1" pin="GND" pad="4"/>
<connect gate="G$1" pin="SHIELD@5" pad="5"/>
<connect gate="G$1" pin="SHIELD@6" pad="6"/>
</connects><technologies><technology name=""/></technologies></device></devices>
</deviceset>
<deviceset name="CP_CAP_SMD_10X10" prefix="C" uservalue="yes">
<gates><gate name="G$1" symbol="CP" x="0" y="0"/></gates>
<devices><device name="" package="CAP_SMD_10X10"><connects>
<connect gate="G$1" pin="1" pad="1"/>
<connect gate="G$1" pin="2" pad="2"/>
</connects><technologies><technology name=""/></technologies></device></devices>
</deviceset>
<deviceset name="C_C0603" prefix="C" uservalue="yes">
<gates><gate name="G$1" symbol="C" x="0" y="0"/></gates>
<devices><device name="" package="C0603"><connects>
<connect gate="G$1" pin="1" pad="1"/>
<connect gate="G$1" pin="2" pad="2"/>
</connects><technologies><technology name=""/></technologies></device></devices>
</deviceset>
<deviceset name="C_C0805" prefix="C" uservalue="yes">
<gates><gate name="G$1" symbol="C" x="0" y="0"/></gates>
<devices><device name="" package="C0805"><connects>
<connect gate="G$1" pin="1" pad="1"/>
<connect gate="G$1" pin="2" pad="2"/>
</connects><technologies><technology name=""/></technologies></device></devices>
</deviceset>
<deviceset name="C_C1206" prefix="C" uservalue="yes">
<gates><gate name="G$1" symbol="C" x="0" y="0"/></gates>
<devices><device name="" package="C1206"><connects>
<connect gate="G$1" pin="1" pad="1"/>
<connect gate="G$1" pin="2" pad="2"/>
</connects><technologies><technology name=""/></technologies></device></devices>
</deviceset>
<deviceset name="C_C1210" prefix="C" uservalue="yes">
<gates><gate name="G$1" symbol="C" x="0" y="0"/></gates>
<devices><device name="" package="C1210"><connects>
<connect gate="G$1" pin="1" pad="1"/>
<connect gate="G$1" pin="2" pad="2"/>
</connects><technologies><technology name=""/></technologies></device></devices>
</deviceset>
<deviceset name="C_C1812" prefix="C" uservalue="yes">
<gates><gate name="G$1" symbol="C" x="0" y="0"/></gates>
<devices><device name="" package="C1812"><connects>
<connect gate="G$1" pin="1" pad="1"/>
<connect gate="G$1" pin="2" pad="2"/>
</connects><technologies><technology name=""/></technologies></device></devices>
</deviceset>
<deviceset name="C_CAP_DISC_7_5" prefix="C" uservalue="yes">
<gates><gate name="G$1" symbol="C" x="0" y="0"/></gates>
<devices><device name="" package="CAP_DISC_7.5"><connects>
<connect gate="G$1" pin="1" pad="1"/>
<connect gate="G$1" pin="2" pad="2"/>
</connects><technologies><technology name=""/></technologies></device></devices>
</deviceset>
<deviceset name="FB_FB0603" prefix="FB" uservalue="yes">
<gates><gate name="G$1" symbol="FB" x="0" y="0"/></gates>
<devices><device name="" package="FB0603"><connects>
<connect gate="G$1" pin="1" pad="1"/>
<connect gate="G$1" pin="2" pad="2"/>
</connects><technologies><technology name=""/></technologies></device></devices>
</deviceset>
<deviceset name="FUSE_FUSE2410" prefix="F" uservalue="yes">
<gates><gate name="G$1" symbol="FUSE" x="0" y="0"/></gates>
<devices><device name="" package="FUSE2410"><connects>
<connect gate="G$1" pin="1" pad="1"/>
<connect gate="G$1" pin="2" pad="2"/>
</connects><technologies><technology name=""/></technologies></device></devices>
</deviceset>
<deviceset name="LED_LED0805" prefix="D" uservalue="yes">
<gates><gate name="G$1" symbol="LED" x="0" y="0"/></gates>
<devices><device name="" package="LED0805"><connects>
<connect gate="G$1" pin="A" pad="2"/>
<connect gate="G$1" pin="K" pad="1"/>
</connects><technologies><technology name=""/></technologies></device></devices>
</deviceset>
<deviceset name="MH_MH_3_2_PE" prefix="MH" uservalue="yes">
<gates><gate name="G$1" symbol="MH" x="0" y="0"/></gates>
<devices><device name="" package="MH_3.2_PE"><connects>
<connect gate="G$1" pin="PE" pad="1"/>
</connects><technologies><technology name=""/></technologies></device></devices>
</deviceset>
<deviceset name="PCM5102A_TSSOP20" prefix="U" uservalue="yes">
<gates><gate name="G$1" symbol="PCM5102A" x="0" y="0"/></gates>
<devices><device name="" package="TSSOP20"><connects>
<connect gate="G$1" pin="DVDD" pad="20"/>
<connect gate="G$1" pin="AVDD" pad="8"/>
<connect gate="G$1" pin="CPVDD" pad="1"/>
<connect gate="G$1" pin="SCK" pad="12"/>
<connect gate="G$1" pin="BCK" pad="13"/>
<connect gate="G$1" pin="LRCK" pad="15"/>
<connect gate="G$1" pin="DIN" pad="14"/>
<connect gate="G$1" pin="XSMT" pad="17"/>
<connect gate="G$1" pin="FMT" pad="16"/>
<connect gate="G$1" pin="FLT" pad="11"/>
<connect gate="G$1" pin="DEMP" pad="10"/>
<connect gate="G$1" pin="DGND" pad="19"/>
<connect gate="G$1" pin="AGND" pad="9"/>
<connect gate="G$1" pin="CPGND" pad="3"/>
<connect gate="G$1" pin="OUTL" pad="6"/>
<connect gate="G$1" pin="OUTR" pad="7"/>
<connect gate="G$1" pin="CAPP" pad="2"/>
<connect gate="G$1" pin="CAPM" pad="4"/>
<connect gate="G$1" pin="VNEG" pad="5"/>
<connect gate="G$1" pin="LDOO" pad="18"/>
</connects><technologies><technology name=""/></technologies></device></devices>
</deviceset>
<deviceset name="R_R0603" prefix="R" uservalue="yes">
<gates><gate name="G$1" symbol="R" x="0" y="0"/></gates>
<devices><device name="" package="R0603"><connects>
<connect gate="G$1" pin="1" pad="1"/>
<connect gate="G$1" pin="2" pad="2"/>
</connects><technologies><technology name=""/></technologies></device></devices>
</deviceset>
<deviceset name="R_R0805" prefix="R" uservalue="yes">
<gates><gate name="G$1" symbol="R" x="0" y="0"/></gates>
<devices><device name="" package="R0805"><connects>
<connect gate="G$1" pin="1" pad="1"/>
<connect gate="G$1" pin="2" pad="2"/>
</connects><technologies><technology name=""/></technologies></device></devices>
</deviceset>
<deviceset name="R_R1206" prefix="R" uservalue="yes">
<gates><gate name="G$1" symbol="R" x="0" y="0"/></gates>
<devices><device name="" package="R1206"><connects>
<connect gate="G$1" pin="1" pad="1"/>
<connect gate="G$1" pin="2" pad="2"/>
</connects><technologies><technology name=""/></technologies></device></devices>
</deviceset>
<deviceset name="R_R2512" prefix="R" uservalue="yes">
<gates><gate name="G$1" symbol="R" x="0" y="0"/></gates>
<devices><device name="" package="R2512"><connects>
<connect gate="G$1" pin="1" pad="1"/>
<connect gate="G$1" pin="2" pad="2"/>
</connects><technologies><technology name=""/></technologies></device></devices>
</deviceset>
<deviceset name="SCHOTTKY_SMA" prefix="D" uservalue="yes">
<gates><gate name="G$1" symbol="SCHOTTKY" x="0" y="0"/></gates>
<devices><device name="" package="SMA"><connects>
<connect gate="G$1" pin="A" pad="2"/>
<connect gate="G$1" pin="K" pad="1"/>
</connects><technologies><technology name=""/></technologies></device></devices>
</deviceset>
<deviceset name="STM32F103RC_LQFP64" prefix="U" uservalue="yes">
<gates><gate name="G$1" symbol="STM32F103RC" x="0" y="0"/></gates>
<devices><device name="" package="LQFP64"><connects>
<connect gate="G$1" pin="VBAT" pad="1"/>
<connect gate="G$1" pin="VDD@1" pad="32"/>
<connect gate="G$1" pin="VDD@2" pad="48"/>
<connect gate="G$1" pin="VDD@3" pad="64"/>
<connect gate="G$1" pin="VDD@4" pad="19"/>
<connect gate="G$1" pin="VDDA" pad="13"/>
<connect gate="G$1" pin="NRST" pad="7"/>
<connect gate="G$1" pin="BOOT0" pad="60"/>
<connect gate="G$1" pin="PD0-OSC_IN" pad="5"/>
<connect gate="G$1" pin="PD1-OSC_OUT" pad="6"/>
<connect gate="G$1" pin="PC0" pad="8"/>
<connect gate="G$1" pin="PC1" pad="9"/>
<connect gate="G$1" pin="PC2" pad="10"/>
<connect gate="G$1" pin="PC3" pad="11"/>
<connect gate="G$1" pin="PC4" pad="24"/>
<connect gate="G$1" pin="PC5" pad="25"/>
<connect gate="G$1" pin="PC6" pad="37"/>
<connect gate="G$1" pin="PC7" pad="38"/>
<connect gate="G$1" pin="PC8" pad="39"/>
<connect gate="G$1" pin="PC9" pad="40"/>
<connect gate="G$1" pin="PC10" pad="51"/>
<connect gate="G$1" pin="PC11" pad="52"/>
<connect gate="G$1" pin="PC12" pad="53"/>
<connect gate="G$1" pin="PC13" pad="2"/>
<connect gate="G$1" pin="PC14-OSC32_IN" pad="3"/>
<connect gate="G$1" pin="PC15-OSC32_OUT" pad="4"/>
<connect gate="G$1" pin="PD2" pad="54"/>
<connect gate="G$1" pin="VSSA" pad="12"/>
<connect gate="G$1" pin="VSS@1" pad="31"/>
<connect gate="G$1" pin="VSS@2" pad="47"/>
<connect gate="G$1" pin="VSS@3" pad="63"/>
<connect gate="G$1" pin="VSS@4" pad="18"/>
<connect gate="G$1" pin="PA0-WKUP" pad="14"/>
<connect gate="G$1" pin="PA1" pad="15"/>
<connect gate="G$1" pin="PA2" pad="16"/>
<connect gate="G$1" pin="PA3" pad="17"/>
<connect gate="G$1" pin="PA4" pad="20"/>
<connect gate="G$1" pin="PA5" pad="21"/>
<connect gate="G$1" pin="PA6" pad="22"/>
<connect gate="G$1" pin="PA7" pad="23"/>
<connect gate="G$1" pin="PA8" pad="41"/>
<connect gate="G$1" pin="PA9" pad="42"/>
<connect gate="G$1" pin="PA10" pad="43"/>
<connect gate="G$1" pin="PA11-USBDM" pad="44"/>
<connect gate="G$1" pin="PA12-USBDP" pad="45"/>
<connect gate="G$1" pin="PA13-SWDIO" pad="46"/>
<connect gate="G$1" pin="PA14-SWCLK" pad="49"/>
<connect gate="G$1" pin="PA15" pad="50"/>
<connect gate="G$1" pin="PB0" pad="26"/>
<connect gate="G$1" pin="PB1" pad="27"/>
<connect gate="G$1" pin="PB2-BOOT1" pad="28"/>
<connect gate="G$1" pin="PB3-SWO" pad="55"/>
<connect gate="G$1" pin="PB4" pad="56"/>
<connect gate="G$1" pin="PB5" pad="57"/>
<connect gate="G$1" pin="PB6" pad="58"/>
<connect gate="G$1" pin="PB7" pad="59"/>
<connect gate="G$1" pin="PB8" pad="61"/>
<connect gate="G$1" pin="PB9" pad="62"/>
<connect gate="G$1" pin="PB10" pad="29"/>
<connect gate="G$1" pin="PB11" pad="30"/>
<connect gate="G$1" pin="PB12-I2S2_WS" pad="33"/>
<connect gate="G$1" pin="PB13-I2S2_CK" pad="34"/>
<connect gate="G$1" pin="PB14" pad="35"/>
<connect gate="G$1" pin="PB15-I2S2_SD" pad="36"/>
</connects><technologies><technology name=""/></technologies></device></devices>
</deviceset>
<deviceset name="TEN8WI_DIP24_MOD" prefix="U" uservalue="yes">
<gates><gate name="G$1" symbol="TEN8WI" x="0" y="0"/></gates>
<devices><device name="" package="DIP24_MOD"><connects>
<connect gate="G$1" pin="+VIN@22" pad="22"/>
<connect gate="G$1" pin="+VIN@23" pad="23"/>
<connect gate="G$1" pin="ON/OFF" pad="1"/>
<connect gate="G$1" pin="-VIN@2" pad="2"/>
<connect gate="G$1" pin="-VIN@3" pad="3"/>
<connect gate="G$1" pin="+VOUT" pad="14"/>
<connect gate="G$1" pin="-VOUT" pad="16"/>
</connects><technologies><technology name=""/></technologies></device></devices>
</deviceset>
<deviceset name="TLV755_SOT23-5" prefix="U" uservalue="yes">
<gates><gate name="G$1" symbol="TLV755" x="0" y="0"/></gates>
<devices><device name="" package="SOT23-5"><connects>
<connect gate="G$1" pin="IN" pad="1"/>
<connect gate="G$1" pin="EN" pad="3"/>
<connect gate="G$1" pin="GND" pad="2"/>
<connect gate="G$1" pin="OUT" pad="5"/>
<connect gate="G$1" pin="NC" pad="4"/>
</connects><technologies><technology name=""/></technologies></device></devices>
</deviceset>
<deviceset name="TP_TP_1_5" prefix="TP" uservalue="yes">
<gates><gate name="G$1" symbol="TP" x="0" y="0"/></gates>
<devices><device name="" package="TP_1.5"><connects>
<connect gate="G$1" pin="TP" pad="1"/>
</connects><technologies><technology name=""/></technologies></device></devices>
</deviceset>
<deviceset name="TVSB_SMC" prefix="D" uservalue="yes">
<gates><gate name="G$1" symbol="TVSB" x="0" y="0"/></gates>
<devices><device name="" package="SMC"><connects>
<connect gate="G$1" pin="1" pad="1"/>
<connect gate="G$1" pin="2" pad="2"/>
</connects><technologies><technology name=""/></technologies></device></devices>
</deviceset>
<deviceset name="TVSB_SOD323" prefix="D" uservalue="yes">
<gates><gate name="G$1" symbol="TVSB" x="0" y="0"/></gates>
<devices><device name="" package="SOD323"><connects>
<connect gate="G$1" pin="1" pad="1"/>
<connect gate="G$1" pin="2" pad="2"/>
</connects><technologies><technology name=""/></technologies></device></devices>
</deviceset>
<deviceset name="TVSU_SMA" prefix="D" uservalue="yes">
<gates><gate name="G$1" symbol="TVSU" x="0" y="0"/></gates>
<devices><device name="" package="SMA"><connects>
<connect gate="G$1" pin="A" pad="2"/>
<connect gate="G$1" pin="K" pad="1"/>
</connects><technologies><technology name=""/></technologies></device></devices>
</deviceset>
<deviceset name="USBLC6_SOT23-6" prefix="U" uservalue="yes">
<gates><gate name="G$1" symbol="USBLC6" x="0" y="0"/></gates>
<devices><device name="" package="SOT23-6"><connects>
<connect gate="G$1" pin="I/O1@1" pad="1"/>
<connect gate="G$1" pin="I/O2@3" pad="3"/>
<connect gate="G$1" pin="GND" pad="2"/>
<connect gate="G$1" pin="I/O1@6" pad="6"/>
<connect gate="G$1" pin="I/O2@4" pad="4"/>
<connect gate="G$1" pin="VBUS" pad="5"/>
</connects><technologies><technology name=""/></technologies></device></devices>
</deviceset>
<deviceset name="XTAL4_XTAL3225" prefix="Y" uservalue="yes">
<gates><gate name="G$1" symbol="XTAL4" x="0" y="0"/></gates>
<devices><device name="" package="XTAL3225"><connects>
<connect gate="G$1" pin="1" pad="1"/>
<connect gate="G$1" pin="3" pad="3"/>
<connect gate="G$1" pin="GND@2" pad="2"/>
<connect gate="G$1" pin="GND@4" pad="4"/>
</connects><technologies><technology name=""/></technologies></device></devices>
</deviceset>
</devicesets>
</library>
</libraries>
<attributes/>
<variantdefs/>
<classes><class number="0" name="default" width="0" drill="0"/></classes>
<parts>
<part name="J1" library="rail_audio" deviceset="CONN_PWR_TB2_5_08" device="" value="IN 24VDC">
<attribute name="MPN" value="MSTB 2,5/2-G-5,08 + spina MSTB 2,5/2-ST-5,08"/>
<attribute name="COSTRUTTORE" value="Phoenix Contact"/>
<attribute name="DESCRIZIONE" value="Morsettiera innestabile 2 poli passo 5.08, ingresso batteria veicolo"/>
</part>
<part name="MH1" library="rail_audio" deviceset="MH_MH_3_2_PE" device="" value="M3 PE">
<attribute name="MPN" value="-"/>
<attribute name="COSTRUTTORE" value="-"/>
<attribute name="DESCRIZIONE" value="Foro di fissaggio M3 metallizzato: collegamento PE alla cassa tramite vite"/>
</part>
<part name="F1" library="rail_audio" deviceset="FUSE_FUSE2410" device="" value="1A T">
<attribute name="MPN" value="0154001.DRT"/>
<attribute name="COSTRUTTORE" value="Littelfuse"/>
<attribute name="DESCRIZIONE" value="Fusibile SMD NANO2 1 A ritardato 125V"/>
</part>
<part name="D2" library="rail_audio" deviceset="TVSB_SMC" device="" value="SMCJ33CA">
<attribute name="MPN" value="SMCJ33CA"/>
<attribute name="COSTRUTTORE" value="Littelfuse"/>
<attribute name="DESCRIZIONE" value="TVS bidirezionale 1500 W, Vwm 33 V (sovratensioni / surge)"/>
</part>
<part name="D1" library="rail_audio" deviceset="SCHOTTKY_SMA" device="" value="STPS2H100A">
<attribute name="MPN" value="STPS2H100A"/>
<attribute name="COSTRUTTORE" value="STMicroelectronics"/>
<attribute name="DESCRIZIONE" value="Schottky 100 V 2 A: protezione inversione polarita' e blocco hold-up"/>
</part>
<part name="C3" library="rail_audio" deviceset="C_C1210" device="" value="1u">
<attribute name="DESCRIZIONE" value="Ceramico 1 uF 100V X7R 1210 (filtro X)"/>
</part>
<part name="L1" library="rail_audio" deviceset="CMC_CMC_SMD_4" device="" value="2x1mH 1A">
<attribute name="MPN" value="da definire (es. Wurth WE-SL5 / Bourns SRF)"/>
<attribute name="COSTRUTTORE" value="-"/>
<attribute name="DESCRIZIONE" value="Induttanza modo comune 2x1 mH, &gt;=1 A, 100 V, -40...+125 C"/>
</part>
<part name="C4" library="rail_audio" deviceset="C_C1210" device="" value="2u2">
<attribute name="DESCRIZIONE" value="Ceramico 2.2 uF 100V X7R 1210"/>
</part>
<part name="C5" library="rail_audio" deviceset="CP_CAP_SMD_10X10" device="" value="220u 50V">
<attribute name="MPN" value="EEE-FK1H221P"/>
<attribute name="COSTRUTTORE" value="Panasonic"/>
<attribute name="DESCRIZIONE" value="Elettrolitico 220 uF 50 V, -40...+105 C, lunga vita (hold-up classe S2)"/>
</part>
<part name="C6" library="rail_audio" deviceset="CP_CAP_SMD_10X10" device="" value="220u 50V">
<attribute name="MPN" value="EEE-FK1H221P"/>
<attribute name="COSTRUTTORE" value="Panasonic"/>
<attribute name="DESCRIZIONE" value="Elettrolitico 220 uF 50 V, -40...+105 C, lunga vita (hold-up classe S2)"/>
</part>
<part name="R2" library="rail_audio" deviceset="R_R0805" device="" value="10k">
<attribute name="DESCRIZIONE" value="Resistore 10k 1% 0805 0.125W (LED ingresso)"/>
</part>
<part name="D4" library="rail_audio" deviceset="LED_LED0805" device="" value="verde">
<attribute name="MPN" value="APT2012LZGCK"/>
<attribute name="COSTRUTTORE" value="Kingbright"/>
<attribute name="DESCRIZIONE" value="LED verde 0805, -40...+85 C"/>
</part>
<part name="U1" library="rail_audio" deviceset="TEN8WI_DIP24_MOD" device="" value="TEN 8-2411WI">
<attribute name="MPN" value="TEN 8-2411WI"/>
<attribute name="COSTRUTTORE" value="TRACO Power"/>
<attribute name="DESCRIZIONE" value="DC/DC isolato 8 W, 9-36 VDC -&gt; 5 V 1.6 A, certificato EN 50155, DIP-24"/>
</part>
<part name="C7" library="rail_audio" deviceset="C_C1206" device="" value="10u">
<attribute name="DESCRIZIONE" value="Ceramico 10 uF 16V X7R 1206"/>
</part>
<part name="D3" library="rail_audio" deviceset="TVSU_SMA" device="" value="SMAJ6.0A">
<attribute name="MPN" value="SMAJ6.0A"/>
<attribute name="COSTRUTTORE" value="Littelfuse"/>
<attribute name="DESCRIZIONE" value="TVS 400 W 6 V, protezione rail 5 V"/>
</part>
<part name="C1" library="rail_audio" deviceset="C_CAP_DISC_7_5" device="" value="4n7 Y2">
<attribute name="MPN" value="da definire (Y2, es. Murata serie DE2)"/>
<attribute name="DESCRIZIONE" value="Ceramico a disco 4.7 nF classe Y2 300 VAC, passo 7.5 mm (primario -&gt; PE)"/>
</part>
<part name="C2" library="rail_audio" deviceset="C_CAP_DISC_7_5" device="" value="4n7 Y2">
<attribute name="MPN" value="da definire (Y2, es. Murata serie DE2)"/>
<attribute name="DESCRIZIONE" value="Ceramico a disco 4.7 nF classe Y2 300 VAC, passo 7.5 mm (primario -&gt; PE)"/>
</part>
<part name="R1" library="rail_audio" deviceset="R_R2512" device="" value="1M">
<attribute name="DESCRIZIONE" value="Resistore 1 M 2512 1 W alta tensione: scarica statica massa logica -&gt; PE"/>
</part>
<part name="C9" library="rail_audio" deviceset="C_CAP_DISC_7_5" device="" value="4n7 Y2">
<attribute name="MPN" value="da definire (Y2, es. Murata serie DE2)"/>
<attribute name="DESCRIZIONE" value="Ceramico a disco 4.7 nF classe Y2 300 VAC, passo 7.5 mm (massa logica -&gt; PE)"/>
</part>
<part name="C10" library="rail_audio" deviceset="C_C0805" device="" value="1u">
<attribute name="DESCRIZIONE" value="Ceramico 1 uF 25V X7R 0805"/>
</part>
<part name="U2" library="rail_audio" deviceset="TLV755_SOT23-5" device="" value="TLV75533PDBVR">
<attribute name="MPN" value="TLV75533PDBVR"/>
<attribute name="COSTRUTTORE" value="Texas Instruments"/>
<attribute name="DESCRIZIONE" value="LDO 3.3 V 500 mA, -40...+125 C"/>
</part>
<part name="C11" library="rail_audio" deviceset="C_C0805" device="" value="2u2">
<attribute name="DESCRIZIONE" value="Ceramico 2.2 uF 16V X7R 0805"/>
</part>
<part name="R3" library="rail_audio" deviceset="R_R0603" device="" value="680">
<attribute name="DESCRIZIONE" value="Resistore 680 1% 0603 0.1W"/>
</part>
<part name="D5" library="rail_audio" deviceset="LED_LED0805" device="" value="verde">
<attribute name="MPN" value="APT2012LZGCK"/>
<attribute name="COSTRUTTORE" value="Kingbright"/>
<attribute name="DESCRIZIONE" value="LED verde 0805, -40...+85 C"/>
</part>
<part name="FB1" library="rail_audio" deviceset="FB_FB0603" device="" value="220R@100M">
<attribute name="MPN" value="BLM18PG221SN1D"/>
<attribute name="COSTRUTTORE" value="Murata"/>
<attribute name="DESCRIZIONE" value="Ferrite 220 ohm @100 MHz 1.4 A 0603"/>
</part>
<part name="C12" library="rail_audio" deviceset="C_C0805" device="" value="1u">
<attribute name="DESCRIZIONE" value="Ceramico 1 uF 25V X7R 0805"/>
</part>
<part name="U3" library="rail_audio" deviceset="TLV755_SOT23-5" device="" value="TLV75533PDBVR">
<attribute name="MPN" value="TLV75533PDBVR"/>
<attribute name="COSTRUTTORE" value="Texas Instruments"/>
<attribute name="DESCRIZIONE" value="LDO 3.3 V 500 mA, -40...+125 C"/>
</part>
<part name="C13" library="rail_audio" deviceset="C_C0805" device="" value="2u2">
<attribute name="DESCRIZIONE" value="Ceramico 2.2 uF 16V X7R 0805"/>
</part>
<part name="R4" library="rail_audio" deviceset="R_R0603" device="" value="10k">
<attribute name="DESCRIZIONE" value="Resistore 10k 1% 0603 0.1W"/>
</part>
<part name="R5" library="rail_audio" deviceset="R_R0603" device="" value="10k">
<attribute name="DESCRIZIONE" value="Resistore 10k 1% 0603 0.1W"/>
</part>
<part name="C14" library="rail_audio" deviceset="C_C0603" device="" value="100n">
<attribute name="DESCRIZIONE" value="Condensatore ceramico 100n 50V X7R 0603"/>
</part>
<part name="TP1" library="rail_audio" deviceset="TP_TP_1_5" device="" value="TP">
<attribute name="DESCRIZIONE" value="Test point"/>
</part>
<part name="TP2" library="rail_audio" deviceset="TP_TP_1_5" device="" value="TP">
<attribute name="DESCRIZIONE" value="Test point"/>
</part>
<part name="TP3" library="rail_audio" deviceset="TP_TP_1_5" device="" value="TP">
<attribute name="DESCRIZIONE" value="Test point"/>
</part>
<part name="TP4" library="rail_audio" deviceset="TP_TP_1_5" device="" value="TP">
<attribute name="DESCRIZIONE" value="Test point"/>
</part>
<part name="TP5" library="rail_audio" deviceset="TP_TP_1_5" device="" value="TP">
<attribute name="DESCRIZIONE" value="Test point (lato primario)"/>
</part>
<part name="TP6" library="rail_audio" deviceset="TP_TP_1_5" device="" value="TP">
<attribute name="DESCRIZIONE" value="Test point (lato primario)"/>
</part>
<part name="U4" library="rail_audio" deviceset="STM32F103RC_LQFP64" device="" value="STM32F103RCT6">
<attribute name="MPN" value="STM32F103RCT6 (variante -40...+105 C: STM32F103RCT7)"/>
<attribute name="COSTRUTTORE" value="STMicroelectronics"/>
<attribute name="DESCRIZIONE" value="MCU Cortex-M3 72 MHz, 256 KB Flash, I2S2/3, USB FS, LQFP64"/>
</part>
<part name="C20" library="rail_audio" deviceset="C_C0603" device="" value="100n">
<attribute name="DESCRIZIONE" value="Condensatore ceramico 100n 50V X7R 0603"/>
</part>
<part name="C21" library="rail_audio" deviceset="C_C0603" device="" value="100n">
<attribute name="DESCRIZIONE" value="Condensatore ceramico 100n 50V X7R 0603"/>
</part>
<part name="C22" library="rail_audio" deviceset="C_C0603" device="" value="100n">
<attribute name="DESCRIZIONE" value="Condensatore ceramico 100n 50V X7R 0603"/>
</part>
<part name="C23" library="rail_audio" deviceset="C_C0603" device="" value="100n">
<attribute name="DESCRIZIONE" value="Condensatore ceramico 100n 50V X7R 0603"/>
</part>
<part name="C24" library="rail_audio" deviceset="C_C0805" device="" value="4u7">
<attribute name="DESCRIZIONE" value="Ceramico 4.7 uF 16V X7R 0805"/>
</part>
<part name="C25" library="rail_audio" deviceset="C_C0603" device="" value="100n">
<attribute name="DESCRIZIONE" value="Condensatore ceramico 100n 50V X7R 0603"/>
</part>
<part name="FB2" library="rail_audio" deviceset="FB_FB0603" device="" value="220R@100M">
<attribute name="MPN" value="BLM18PG221SN1D"/>
<attribute name="COSTRUTTORE" value="Murata"/>
<attribute name="DESCRIZIONE" value="Ferrite 220 ohm @100 MHz 0603 (VDDA)"/>
</part>
<part name="C26" library="rail_audio" deviceset="C_C0805" device="" value="1u">
<attribute name="DESCRIZIONE" value="Ceramico 1 uF 16V X7R 0805"/>
</part>
<part name="C27" library="rail_audio" deviceset="C_C0603" device="" value="10n">
<attribute name="DESCRIZIONE" value="Condensatore ceramico 10n 50V X7R 0603"/>
</part>
<part name="Y1" library="rail_audio" deviceset="XTAL4_XTAL3225" device="" value="8MHz">
<attribute name="MPN" value="da definire (8 MHz, CL 10 pF, +/-20 ppm, -40...+85 C, 3225)"/>
<attribute name="COSTRUTTORE" value="-"/>
<attribute name="DESCRIZIONE" value="Quarzo 8 MHz SMD 3.2x2.5 (HSE -&gt; PLL 72 MHz / USB 48 MHz)"/>
</part>
<part name="C29" library="rail_audio" deviceset="C_C0603" device="" value="12p">
<attribute name="DESCRIZIONE" value="Ceramico 12 pF 50V C0G 0603"/>
</part>
<part name="C30" library="rail_audio" deviceset="C_C0603" device="" value="12p">
<attribute name="DESCRIZIONE" value="Ceramico 12 pF 50V C0G 0603"/>
</part>
<part name="C28" library="rail_audio" deviceset="C_C0603" device="" value="100n">
<attribute name="DESCRIZIONE" value="Condensatore ceramico 100n 50V X7R 0603"/>
</part>
<part name="R10" library="rail_audio" deviceset="R_R0603" device="" value="10k">
<attribute name="DESCRIZIONE" value="Resistore 10k 1% 0603 0.1W"/>
</part>
<part name="R11" library="rail_audio" deviceset="R_R0603" device="" value="10k">
<attribute name="DESCRIZIONE" value="Resistore 10k 1% 0603 0.1W"/>
</part>
<part name="J2" library="rail_audio" deviceset="CONN_SWD_SWD_2X5_1_27" device="" value="SWD">
<attribute name="MPN" value="FTSH-105-01-L-DV-K"/>
<attribute name="COSTRUTTORE" value="Samtec"/>
<attribute name="DESCRIZIONE" value="Header 2x5 1.27 mm Cortex Debug (SWD), solo produzione/manutenzione"/>
</part>
<part name="R12" library="rail_audio" deviceset="R_R0603" device="" value="1k">
<attribute name="DESCRIZIONE" value="Resistore 1k 1% 0603 0.1W"/>
</part>
<part name="D10" library="rail_audio" deviceset="LED_LED0805" device="" value="verde">
<attribute name="MPN" value="APT2012LZGCK"/>
<attribute name="COSTRUTTORE" value="Kingbright"/>
<attribute name="DESCRIZIONE" value="LED verde 0805, -40...+85 C"/>
</part>
<part name="R13" library="rail_audio" deviceset="R_R0603" device="" value="1k">
<attribute name="DESCRIZIONE" value="Resistore 1k 1% 0603 0.1W"/>
</part>
<part name="D11" library="rail_audio" deviceset="LED_LED0805" device="" value="rosso">
<attribute name="MPN" value="APT2012SURCK"/>
<attribute name="COSTRUTTORE" value="Kingbright"/>
<attribute name="DESCRIZIONE" value="LED rosso 0805, -40...+85 C"/>
</part>
<part name="R14" library="rail_audio" deviceset="R_R0603" device="" value="1k">
<attribute name="DESCRIZIONE" value="Resistore 1k 1% 0603 0.1W"/>
</part>
<part name="D12" library="rail_audio" deviceset="LED_LED0805" device="" value="giallo">
<attribute name="MPN" value="APT2012SYCK"/>
<attribute name="COSTRUTTORE" value="Kingbright"/>
<attribute name="DESCRIZIONE" value="LED giallo 0805, -40...+85 C"/>
</part>
<part name="R15" library="rail_audio" deviceset="R_R0603" device="" value="150">
<attribute name="DESCRIZIONE" value="Resistore 150 1% 0603 0.1W"/>
</part>
<part name="D13" library="rail_audio" deviceset="LED_LED0805" device="" value="blu">
<attribute name="MPN" value="APT2012QBC/D"/>
<attribute name="COSTRUTTORE" value="Kingbright"/>
<attribute name="DESCRIZIONE" value="LED blu 0805, -40...+85 C"/>
</part>
<part name="U5" library="rail_audio" deviceset="PCM5102A_TSSOP20" device="" value="PCM5102AQPWRQ1">
<attribute name="MPN" value="PCM5102AQPWRQ1"/>
<attribute name="COSTRUTTORE" value="Texas Instruments"/>
<attribute name="DESCRIZIONE" value="DAC audio stereo 32 bit 384 kHz I2S, 2.1 Vrms, AEC-Q100 -40...+125 C, TSSOP-20"/>
</part>
<part name="R30" library="rail_audio" deviceset="R_R0603" device="" value="33">
<attribute name="DESCRIZIONE" value="Resistore 33 ohm 0603: terminazione serie linea I2S"/>
</part>
<part name="R31" library="rail_audio" deviceset="R_R0603" device="" value="33">
<attribute name="DESCRIZIONE" value="Resistore 33 ohm 0603: terminazione serie linea I2S"/>
</part>
<part name="R32" library="rail_audio" deviceset="R_R0603" device="" value="33">
<attribute name="DESCRIZIONE" value="Resistore 33 ohm 0603: terminazione serie linea I2S"/>
</part>
<part name="R33" library="rail_audio" deviceset="R_R0603" device="" value="33">
<attribute name="DESCRIZIONE" value="Resistore 33 ohm 0603: terminazione serie linea I2S"/>
</part>
<part name="R34" library="rail_audio" deviceset="R_R0603" device="" value="0 DNP">
<attribute name="DESCRIZIONE" value="0 ohm NON MONTATO: con R34 montata e R30 tolta il DAC usa il PLL interno su BCK"/>
</part>
<part name="R35" library="rail_audio" deviceset="R_R0603" device="" value="10k">
<attribute name="DESCRIZIONE" value="Pull-down 10k: DAC in mute durante il reset"/>
</part>
<part name="C31" library="rail_audio" deviceset="C_C0603" device="" value="100n">
<attribute name="DESCRIZIONE" value="Condensatore ceramico 100n 50V X7R 0603"/>
</part>
<part name="C32" library="rail_audio" deviceset="C_C0805" device="" value="10u">
<attribute name="DESCRIZIONE" value="Ceramico 10 uF 10V X7R 0805"/>
</part>
<part name="C33" library="rail_audio" deviceset="C_C0603" device="" value="100n">
<attribute name="DESCRIZIONE" value="Condensatore ceramico 100n 50V X7R 0603"/>
</part>
<part name="C34" library="rail_audio" deviceset="C_C0805" device="" value="10u">
<attribute name="DESCRIZIONE" value="Ceramico 10 uF 10V X7R 0805"/>
</part>
<part name="C35" library="rail_audio" deviceset="C_C0603" device="" value="100n">
<attribute name="DESCRIZIONE" value="Condensatore ceramico 100n 50V X7R 0603"/>
</part>
<part name="C36" library="rail_audio" deviceset="C_C0805" device="" value="10u">
<attribute name="DESCRIZIONE" value="Ceramico 10 uF 10V X7R 0805"/>
</part>
<part name="C37" library="rail_audio" deviceset="C_C0805" device="" value="2u2">
<attribute name="DESCRIZIONE" value="Ceramico 2.2 uF 16V X7R 0805 (charge pump)"/>
</part>
<part name="C38" library="rail_audio" deviceset="C_C0805" device="" value="2u2">
<attribute name="DESCRIZIONE" value="Ceramico 2.2 uF 16V X7R 0805"/>
</part>
<part name="C39" library="rail_audio" deviceset="C_C0805" device="" value="1u">
<attribute name="DESCRIZIONE" value="Ceramico 1 uF 16V X7R 0805"/>
</part>
<part name="R36" library="rail_audio" deviceset="R_R0603" device="" value="470">
<attribute name="DESCRIZIONE" value="Resistore 470 1% 0603 0.1W"/>
</part>
<part name="R37" library="rail_audio" deviceset="R_R0603" device="" value="470">
<attribute name="DESCRIZIONE" value="Resistore 470 1% 0603 0.1W"/>
</part>
<part name="C40" library="rail_audio" deviceset="C_C0603" device="" value="2n2">
<attribute name="DESCRIZIONE" value="Ceramico 2.2 nF 50V C0G 0603 (filtro RC uscita)"/>
</part>
<part name="C41" library="rail_audio" deviceset="C_C0603" device="" value="2n2">
<attribute name="DESCRIZIONE" value="Ceramico 2.2 nF 50V C0G 0603 (filtro RC uscita)"/>
</part>
<part name="D30" library="rail_audio" deviceset="TVSB_SOD323" device="" value="PESD5V0S1BA">
<attribute name="MPN" value="PESD5V0S1BA"/>
<attribute name="COSTRUTTORE" value="Nexperia"/>
<attribute name="DESCRIZIONE" value="Protezione ESD bidirezionale 5 V SOD-323"/>
</part>
<part name="D31" library="rail_audio" deviceset="TVSB_SOD323" device="" value="PESD5V0S1BA">
<attribute name="MPN" value="PESD5V0S1BA"/>
<attribute name="COSTRUTTORE" value="Nexperia"/>
<attribute name="DESCRIZIONE" value="Protezione ESD bidirezionale 5 V SOD-323"/>
</part>
<part name="J3" library="rail_audio" deviceset="CONN_AUDIO_TB3_3_81" device="" value="LINE OUT">
<attribute name="MPN" value="MC 1,5/3-G-3,81 (1803280) + spina"/>
<attribute name="COSTRUTTORE" value="Phoenix Contact"/>
<attribute name="DESCRIZIONE" value="Morsettiera innestabile 3 poli passo 3.81: uscita linea verso amplificatore PA"/>
</part>
<part name="J4" library="rail_audio" deviceset="CONN_USBB_USB_B_THT" device="" value="USB-B">
<attribute name="MPN" value="61400416121"/>
<attribute name="COSTRUTTORE" value="Wurth Elektronik"/>
<attribute name="DESCRIZIONE" value="Connettore USB 2.0 tipo B femmina THT (robusto, porta di manutenzione)"/>
</part>
<part name="U6" library="rail_audio" deviceset="USBLC6_SOT23-6" device="" value="USBLC6-2SC6">
<attribute name="MPN" value="USBLC6-2SC6"/>
<attribute name="COSTRUTTORE" value="STMicroelectronics"/>
<attribute name="DESCRIZIONE" value="Protezione ESD USB IEC 61000-4-2 livello 4"/>
</part>
<part name="L2" library="rail_audio" deviceset="CMC_CMC_0805_4" device="" value="90R@100M">
<attribute name="MPN" value="744231091"/>
<attribute name="COSTRUTTORE" value="Wurth Elektronik"/>
<attribute name="DESCRIZIONE" value="Induttanza modo comune USB 90 ohm @100 MHz 0805"/>
</part>
<part name="R40" library="rail_audio" deviceset="R_R0603" device="" value="22">
<attribute name="DESCRIZIONE" value="Resistore 22 ohm 0603: adattamento impedenza USB FS"/>
</part>
<part name="R41" library="rail_audio" deviceset="R_R0603" device="" value="22">
<attribute name="DESCRIZIONE" value="Resistore 22 ohm 0603: adattamento impedenza USB FS"/>
</part>
<part name="R42" library="rail_audio" deviceset="R_R0603" device="" value="1k5">
<attribute name="DESCRIZIONE" value="Pull-up 1.5k su D+ comandato da PC8 (soft-connect)"/>
</part>
<part name="R43" library="rail_audio" deviceset="R_R0603" device="" value="22k">
<attribute name="DESCRIZIONE" value="Resistore 22k 1% 0603 0.1W"/>
</part>
<part name="R44" library="rail_audio" deviceset="R_R0603" device="" value="33k">
<attribute name="DESCRIZIONE" value="Resistore 33k 1% 0603 0.1W"/>
</part>
<part name="C42" library="rail_audio" deviceset="C_C0603" device="" value="100n">
<attribute name="DESCRIZIONE" value="Condensatore ceramico 100n 50V X7R 0603"/>
</part>
<part name="C43" library="rail_audio" deviceset="C_C0805" device="" value="1u">
<attribute name="DESCRIZIONE" value="Ceramico 1 uF 16V X7R 0805"/>
</part>
<part name="R45" library="rail_audio" deviceset="R_R1206" device="" value="1M">
<attribute name="DESCRIZIONE" value="Resistore 1 M 1206 200 V: schermo USB -&gt; massa"/>
</part>
<part name="C44" library="rail_audio" deviceset="C_C1812" device="" value="4n7 2kV">
<attribute name="DESCRIZIONE" value="Ceramico 4.7 nF 2 kV X7R 1812: schermo USB -&gt; massa"/>
</part>
</parts>
<sheets>
<sheet><description>Ingresso 24 VDC EN 50155 e alimentazioni</description><plain>
<wire x1="12.7" y1="182.88" x2="406.4" y2="182.88" width="0.1524" layer="97" style="shortdash"/>
<wire x1="406.4" y1="182.88" x2="406.4" y2="274.32" width="0.1524" layer="97" style="shortdash"/>
<wire x1="406.4" y1="274.32" x2="12.7" y2="274.32" width="0.1524" layer="97" style="shortdash"/>
<wire x1="12.7" y1="274.32" x2="12.7" y2="182.88" width="0.1524" layer="97" style="shortdash"/>
<text x="13.97" y="271.52" size="1.778" layer="97">INGRESSO BATTERIA 24 VDC (lato primario, non isolato) -&gt; DC/DC isolato</text>
<wire x1="12.7" y1="111.76" x2="325.12" y2="111.76" width="0.1524" layer="97" style="shortdash"/>
<wire x1="325.12" y1="111.76" x2="325.12" y2="177.8" width="0.1524" layer="97" style="shortdash"/>
<wire x1="325.12" y1="177.8" x2="12.7" y2="177.8" width="0.1524" layer="97" style="shortdash"/>
<wire x1="12.7" y1="177.8" x2="12.7" y2="111.76" width="0.1524" layer="97" style="shortdash"/>
<text x="13.97" y="175" size="1.778" layer="97">PROTEZIONE MASSA / PE  -  LDO 3V3 DIGITALE  -  DIAGNOSTICA</text>
<wire x1="12.7" y1="45.72" x2="266.7" y2="45.72" width="0.1524" layer="97" style="shortdash"/>
<wire x1="266.7" y1="45.72" x2="266.7" y2="106.68" width="0.1524" layer="97" style="shortdash"/>
<wire x1="266.7" y1="106.68" x2="12.7" y2="106.68" width="0.1524" layer="97" style="shortdash"/>
<wire x1="12.7" y1="106.68" x2="12.7" y2="45.72" width="0.1524" layer="97" style="shortdash"/>
<text x="13.97" y="103.88" size="1.778" layer="97">LDO 3V3 ANALOGICO (DAC)</text>
<wire x1="330.2" y1="111.76" x2="406.4" y2="111.76" width="0.1524" layer="97" style="shortdash"/>
<wire x1="406.4" y1="111.76" x2="406.4" y2="177.8" width="0.1524" layer="97" style="shortdash"/>
<wire x1="406.4" y1="177.8" x2="330.2" y2="177.8" width="0.1524" layer="97" style="shortdash"/>
<wire x1="330.2" y1="177.8" x2="330.2" y2="111.76" width="0.1524" layer="97" style="shortdash"/>
<text x="331.47" y="175" size="1.778" layer="97">TEST POINT</text>
<text x="17.78" y="172.72" size="1.6" layer="97">Y-cap e RC verso PE: montare solo se compatibili</text>
<text x="17.78" y="168.148" size="1.6" layer="97">con la prova di isolamento (EN 50155 / EN 50124-1).</text>
<text x="279.4" y="106.68" size="1.8" layer="97">Un = 24 VDC  (EN 50155: 0.7-1.25 Un continuo = 16.8-30 V;</text>
<text x="279.4" y="103.124" size="1.8" layer="97">0.6 Un 100 ms = 14.4 V; 1.4 Un 1 s = 33.6 V)</text>
<text x="279.4" y="97.028" size="1.8" layer="97">Interruzione classe S2 (10 ms): hold-up C5+C6 = 440 uF</text>
<text x="279.4" y="93.472" size="1.8" layer="97">t = C(V1^2-V2^2)/2P = 440u(15.9^2-9^2)/(2*2.5W) = 15 ms</text>
<text x="279.4" y="87.376" size="1.8" layer="97">VMON_5V -&gt; PA0 (ADC): diagnostica rail 5 V</text>
<text x="279.4" y="81.28" size="1.8" layer="97">U1 pin 1 (ON/OFF) aperto = acceso: verificare datasheet</text>
<text x="279.4" y="77.724" size="1.8" layer="97">TRACO prima del layout (pin-out DIP-24 standard).</text>
</plain><instances>
<instance part="J1" gate="G$1" x="30.48" y="218.44" smashed="yes" rot="R0">
<attribute name="NAME" x="25.4" y="224.52" size="1.778" layer="95"/>
<attribute name="VALUE" x="25.4" y="210.56" size="1.778" layer="96"/>
</instance>
<instance part="MH1" gate="G$1" x="60.96" y="200.66" smashed="yes" rot="R0">
<attribute name="NAME" x="62.96" y="201.66" size="1.778" layer="95"/>
<attribute name="VALUE" x="62.96" y="199.66" size="1.778" layer="96"/>
</instance>
<instance part="F1" gate="G$1" x="71.12" y="228.6" smashed="yes" rot="R0">
<attribute name="NAME" x="68.58" y="230.2" size="1.778" layer="95"/>
<attribute name="VALUE" x="68.58" y="225.4" size="1.778" layer="96"/>
</instance>
<instance part="D2" gate="G$1" x="101.6" y="218.44" smashed="yes" rot="R90">
<attribute name="NAME" x="103.6" y="219.04" size="1.778" layer="95"/>
<attribute name="VALUE" x="103.6" y="216.24" size="1.778" layer="96"/>
</instance>
<instance part="D1" gate="G$1" x="132.08" y="228.6" smashed="yes" rot="R0">
<attribute name="NAME" x="129.54" y="230.2" size="1.778" layer="95"/>
<attribute name="VALUE" x="129.54" y="225.4" size="1.778" layer="96"/>
</instance>
<instance part="C3" gate="G$1" x="162.56" y="218.44" smashed="yes" rot="R270">
<attribute name="NAME" x="164.56" y="219.04" size="1.778" layer="95"/>
<attribute name="VALUE" x="164.56" y="216.24" size="1.778" layer="96"/>
</instance>
<instance part="L1" gate="G$1" x="198.12" y="220.98" smashed="yes" rot="R0">
<attribute name="NAME" x="190.5" y="227.584" size="1.778" layer="95"/>
<attribute name="VALUE" x="190.5" y="212.852" size="1.778" layer="96"/>
</instance>
<instance part="C4" gate="G$1" x="233.68" y="218.44" smashed="yes" rot="R270">
<attribute name="NAME" x="235.68" y="219.04" size="1.778" layer="95"/>
<attribute name="VALUE" x="235.68" y="216.24" size="1.778" layer="96"/>
</instance>
<instance part="C5" gate="G$1" x="254" y="218.44" smashed="yes" rot="R270">
<attribute name="NAME" x="256" y="219.04" size="1.778" layer="95"/>
<attribute name="VALUE" x="256" y="216.24" size="1.778" layer="96"/>
</instance>
<instance part="C6" gate="G$1" x="274.32" y="218.44" smashed="yes" rot="R270">
<attribute name="NAME" x="276.32" y="219.04" size="1.778" layer="95"/>
<attribute name="VALUE" x="276.32" y="216.24" size="1.778" layer="96"/>
</instance>
<instance part="R2" gate="G$1" x="294.64" y="233.68" smashed="yes" rot="R270">
<attribute name="NAME" x="296.64" y="234.28" size="1.778" layer="95"/>
<attribute name="VALUE" x="296.64" y="231.48" size="1.778" layer="96"/>
</instance>
<instance part="D4" gate="G$1" x="294.64" y="208.28" smashed="yes" rot="R270">
<attribute name="NAME" x="296.64" y="208.88" size="1.778" layer="95"/>
<attribute name="VALUE" x="296.64" y="206.08" size="1.778" layer="96"/>
</instance>
<instance part="U1" gate="G$1" x="335.28" y="218.44" smashed="yes" rot="R0">
<attribute name="NAME" x="322.58" y="229.6" size="1.778" layer="95"/>
<attribute name="VALUE" x="322.58" y="205.48" size="1.778" layer="96"/>
</instance>
<instance part="C7" gate="G$1" x="370.84" y="218.44" smashed="yes" rot="R270">
<attribute name="NAME" x="372.84" y="219.04" size="1.778" layer="95"/>
<attribute name="VALUE" x="372.84" y="216.24" size="1.778" layer="96"/>
</instance>
<instance part="D3" gate="G$1" x="386.08" y="218.44" smashed="yes" rot="R90">
<attribute name="NAME" x="388.08" y="219.04" size="1.778" layer="95"/>
<attribute name="VALUE" x="388.08" y="216.24" size="1.778" layer="96"/>
</instance>
<instance part="C1" gate="G$1" x="55.88" y="152.4" smashed="yes" rot="R270">
<attribute name="NAME" x="57.88" y="153" size="1.778" layer="95"/>
<attribute name="VALUE" x="57.88" y="150.2" size="1.778" layer="96"/>
</instance>
<instance part="C2" gate="G$1" x="76.2" y="152.4" smashed="yes" rot="R270">
<attribute name="NAME" x="78.2" y="153" size="1.778" layer="95"/>
<attribute name="VALUE" x="78.2" y="150.2" size="1.778" layer="96"/>
</instance>
<instance part="R1" gate="G$1" x="106.68" y="152.4" smashed="yes" rot="R270">
<attribute name="NAME" x="108.68" y="153" size="1.778" layer="95"/>
<attribute name="VALUE" x="108.68" y="150.2" size="1.778" layer="96"/>
</instance>
<instance part="C9" gate="G$1" x="127" y="152.4" smashed="yes" rot="R270">
<attribute name="NAME" x="129" y="153" size="1.778" layer="95"/>
<attribute name="VALUE" x="129" y="150.2" size="1.778" layer="96"/>
</instance>
<instance part="C10" gate="G$1" x="162.56" y="152.4" smashed="yes" rot="R270">
<attribute name="NAME" x="164.56" y="153" size="1.778" layer="95"/>
<attribute name="VALUE" x="164.56" y="150.2" size="1.778" layer="96"/>
</instance>
<instance part="U2" gate="G$1" x="203.2" y="154.94" smashed="yes" rot="R0">
<attribute name="NAME" x="195.58" y="161.02" size="1.778" layer="95"/>
<attribute name="VALUE" x="195.58" y="147.06" size="1.778" layer="96"/>
</instance>
<instance part="C11" gate="G$1" x="243.84" y="152.4" smashed="yes" rot="R270">
<attribute name="NAME" x="245.84" y="153" size="1.778" layer="95"/>
<attribute name="VALUE" x="245.84" y="150.2" size="1.778" layer="96"/>
</instance>
<instance part="R3" gate="G$1" x="264.16" y="162.56" smashed="yes" rot="R270">
<attribute name="NAME" x="266.16" y="163.16" size="1.778" layer="95"/>
<attribute name="VALUE" x="266.16" y="160.36" size="1.778" layer="96"/>
</instance>
<instance part="D5" gate="G$1" x="264.16" y="137.16" smashed="yes" rot="R270">
<attribute name="NAME" x="266.16" y="137.76" size="1.778" layer="95"/>
<attribute name="VALUE" x="266.16" y="134.96" size="1.778" layer="96"/>
</instance>
<instance part="FB1" gate="G$1" x="177.8" y="91.44" smashed="yes" rot="R0">
<attribute name="NAME" x="175.26" y="93.04" size="1.778" layer="95"/>
<attribute name="VALUE" x="175.26" y="88.24" size="1.778" layer="96"/>
</instance>
<instance part="C12" gate="G$1" x="162.56" y="66.04" smashed="yes" rot="R270">
<attribute name="NAME" x="164.56" y="66.64" size="1.778" layer="95"/>
<attribute name="VALUE" x="164.56" y="63.84" size="1.778" layer="96"/>
</instance>
<instance part="U3" gate="G$1" x="203.2" y="68.58" smashed="yes" rot="R0">
<attribute name="NAME" x="195.58" y="74.66" size="1.778" layer="95"/>
<attribute name="VALUE" x="195.58" y="60.7" size="1.778" layer="96"/>
</instance>
<instance part="C13" gate="G$1" x="243.84" y="66.04" smashed="yes" rot="R270">
<attribute name="NAME" x="245.84" y="66.64" size="1.778" layer="95"/>
<attribute name="VALUE" x="245.84" y="63.84" size="1.778" layer="96"/>
</instance>
<instance part="R4" gate="G$1" x="294.64" y="167.64" smashed="yes" rot="R270">
<attribute name="NAME" x="296.64" y="168.24" size="1.778" layer="95"/>
<attribute name="VALUE" x="296.64" y="165.44" size="1.778" layer="96"/>
</instance>
<instance part="R5" gate="G$1" x="294.64" y="127" smashed="yes" rot="R270">
<attribute name="NAME" x="296.64" y="127.6" size="1.778" layer="95"/>
<attribute name="VALUE" x="296.64" y="124.8" size="1.778" layer="96"/>
</instance>
<instance part="C14" gate="G$1" x="314.96" y="127" smashed="yes" rot="R270">
<attribute name="NAME" x="316.96" y="127.6" size="1.778" layer="95"/>
<attribute name="VALUE" x="316.96" y="124.8" size="1.778" layer="96"/>
</instance>
<instance part="TP1" gate="G$1" x="345.44" y="157.48" smashed="yes" rot="R0">
<attribute name="NAME" x="346.964" y="157.98" size="1.778" layer="95"/>
<attribute name="VALUE" x="346.964" y="155.98" size="1.778" layer="96"/>
</instance>
<instance part="TP2" gate="G$1" x="360.68" y="157.48" smashed="yes" rot="R0">
<attribute name="NAME" x="362.204" y="157.98" size="1.778" layer="95"/>
<attribute name="VALUE" x="362.204" y="155.98" size="1.778" layer="96"/>
</instance>
<instance part="TP3" gate="G$1" x="375.92" y="157.48" smashed="yes" rot="R0">
<attribute name="NAME" x="377.444" y="157.98" size="1.778" layer="95"/>
<attribute name="VALUE" x="377.444" y="155.98" size="1.778" layer="96"/>
</instance>
<instance part="TP4" gate="G$1" x="391.16" y="157.48" smashed="yes" rot="R0">
<attribute name="NAME" x="392.684" y="157.98" size="1.778" layer="95"/>
<attribute name="VALUE" x="392.684" y="155.98" size="1.778" layer="96"/>
</instance>
<instance part="TP5" gate="G$1" x="345.44" y="121.92" smashed="yes" rot="R0">
<attribute name="NAME" x="346.964" y="122.42" size="1.778" layer="95"/>
<attribute name="VALUE" x="346.964" y="120.42" size="1.778" layer="96"/>
</instance>
<instance part="TP6" gate="G$1" x="360.68" y="121.92" smashed="yes" rot="R0">
<attribute name="NAME" x="362.204" y="122.42" size="1.778" layer="95"/>
<attribute name="VALUE" x="362.204" y="120.42" size="1.778" layer="96"/>
</instance>
</instances><busses/><nets>
<net name="VIN_P_RAW" class="0">
<segment>
<pinref part="J1" gate="G$1" pin="+VIN"/>
<wire x1="38.1" y1="220.98" x2="40.64" y2="220.98" width="0.1524" layer="91"/>
<label x="40.64" y="220.98" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="F1" gate="G$1" pin="1"/>
<wire x1="66.04" y1="228.6" x2="63.5" y2="228.6" width="0.1524" layer="91"/>
<label x="63.5" y="228.6" size="1.778" layer="95" rot="R180"/>
</segment>
</net>
<net name="VIN_N" class="0">
<segment>
<pinref part="J1" gate="G$1" pin="-VIN"/>
<wire x1="38.1" y1="218.44" x2="40.64" y2="218.44" width="0.1524" layer="91"/>
<label x="40.64" y="218.44" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="D2" gate="G$1" pin="1"/>
<wire x1="101.6" y1="213.36" x2="101.6" y2="210.82" width="0.1524" layer="91"/>
<label x="101.6" y="210.82" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="C3" gate="G$1" pin="2"/>
<wire x1="162.56" y1="213.36" x2="162.56" y2="210.82" width="0.1524" layer="91"/>
<label x="162.56" y="210.82" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="L1" gate="G$1" pin="2"/>
<wire x1="187.96" y1="218.44" x2="185.42" y2="218.44" width="0.1524" layer="91"/>
<label x="185.42" y="218.44" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="C2" gate="G$1" pin="1"/>
<wire x1="76.2" y1="157.48" x2="76.2" y2="160.02" width="0.1524" layer="91"/>
<label x="76.2" y="160.02" size="1.778" layer="95" rot="R90"/>
</segment>
</net>
<net name="PE" class="0">
<segment>
<pinref part="MH1" gate="G$1" pin="PE"/>
<wire x1="60.96" y1="198.12" x2="60.96" y2="195.58" width="0.1524" layer="91"/>
<label x="60.96" y="195.58" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="C1" gate="G$1" pin="2"/>
<wire x1="55.88" y1="147.32" x2="55.88" y2="144.78" width="0.1524" layer="91"/>
<label x="55.88" y="144.78" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="C2" gate="G$1" pin="2"/>
<wire x1="76.2" y1="147.32" x2="76.2" y2="144.78" width="0.1524" layer="91"/>
<label x="76.2" y="144.78" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="R1" gate="G$1" pin="2"/>
<wire x1="106.68" y1="147.32" x2="106.68" y2="144.78" width="0.1524" layer="91"/>
<label x="106.68" y="144.78" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="C9" gate="G$1" pin="2"/>
<wire x1="127" y1="147.32" x2="127" y2="144.78" width="0.1524" layer="91"/>
<label x="127" y="144.78" size="1.778" layer="95" rot="R270"/>
</segment>
</net>
<net name="VIN_F" class="0">
<segment>
<pinref part="F1" gate="G$1" pin="2"/>
<wire x1="76.2" y1="228.6" x2="78.74" y2="228.6" width="0.1524" layer="91"/>
<label x="78.74" y="228.6" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="D2" gate="G$1" pin="2"/>
<wire x1="101.6" y1="223.52" x2="101.6" y2="226.06" width="0.1524" layer="91"/>
<label x="101.6" y="226.06" size="1.778" layer="95" rot="R90"/>
</segment>
<segment>
<pinref part="D1" gate="G$1" pin="A"/>
<wire x1="127" y1="228.6" x2="124.46" y2="228.6" width="0.1524" layer="91"/>
<label x="124.46" y="228.6" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="C1" gate="G$1" pin="1"/>
<wire x1="55.88" y1="157.48" x2="55.88" y2="160.02" width="0.1524" layer="91"/>
<label x="55.88" y="160.02" size="1.778" layer="95" rot="R90"/>
</segment>
</net>
<net name="VIN_RP" class="0">
<segment>
<pinref part="D1" gate="G$1" pin="K"/>
<wire x1="137.16" y1="228.6" x2="139.7" y2="228.6" width="0.1524" layer="91"/>
<label x="139.7" y="228.6" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="C3" gate="G$1" pin="1"/>
<wire x1="162.56" y1="223.52" x2="162.56" y2="226.06" width="0.1524" layer="91"/>
<label x="162.56" y="226.06" size="1.778" layer="95" rot="R90"/>
</segment>
<segment>
<pinref part="L1" gate="G$1" pin="1"/>
<wire x1="187.96" y1="223.52" x2="185.42" y2="223.52" width="0.1524" layer="91"/>
<label x="185.42" y="223.52" size="1.778" layer="95" rot="R180"/>
</segment>
</net>
<net name="VIN_FILT" class="0">
<segment>
<pinref part="L1" gate="G$1" pin="4"/>
<wire x1="208.28" y1="223.52" x2="210.82" y2="223.52" width="0.1524" layer="91"/>
<label x="210.82" y="223.52" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="C4" gate="G$1" pin="1"/>
<wire x1="233.68" y1="223.52" x2="233.68" y2="226.06" width="0.1524" layer="91"/>
<label x="233.68" y="226.06" size="1.778" layer="95" rot="R90"/>
</segment>
<segment>
<pinref part="C5" gate="G$1" pin="1"/>
<wire x1="254" y1="223.52" x2="254" y2="226.06" width="0.1524" layer="91"/>
<label x="254" y="226.06" size="1.778" layer="95" rot="R90"/>
</segment>
<segment>
<pinref part="C6" gate="G$1" pin="1"/>
<wire x1="274.32" y1="223.52" x2="274.32" y2="226.06" width="0.1524" layer="91"/>
<label x="274.32" y="226.06" size="1.778" layer="95" rot="R90"/>
</segment>
<segment>
<pinref part="R2" gate="G$1" pin="1"/>
<wire x1="294.64" y1="238.76" x2="294.64" y2="241.3" width="0.1524" layer="91"/>
<label x="294.64" y="241.3" size="1.778" layer="95" rot="R90"/>
</segment>
<segment>
<pinref part="U1" gate="G$1" pin="+VIN@22"/>
<wire x1="317.5" y1="226.06" x2="314.96" y2="226.06" width="0.1524" layer="91"/>
<label x="314.96" y="226.06" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="U1" gate="G$1" pin="+VIN@23"/>
<wire x1="317.5" y1="223.52" x2="314.96" y2="223.52" width="0.1524" layer="91"/>
<label x="314.96" y="223.52" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="TP5" gate="G$1" pin="TP"/>
<wire x1="345.44" y1="119.38" x2="345.44" y2="116.84" width="0.1524" layer="91"/>
<label x="345.44" y="116.84" size="1.778" layer="95" rot="R270"/>
</segment>
</net>
<net name="VIN_RTN" class="0">
<segment>
<pinref part="L1" gate="G$1" pin="3"/>
<wire x1="208.28" y1="218.44" x2="210.82" y2="218.44" width="0.1524" layer="91"/>
<label x="210.82" y="218.44" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="C4" gate="G$1" pin="2"/>
<wire x1="233.68" y1="213.36" x2="233.68" y2="210.82" width="0.1524" layer="91"/>
<label x="233.68" y="210.82" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="C5" gate="G$1" pin="2"/>
<wire x1="254" y1="213.36" x2="254" y2="210.82" width="0.1524" layer="91"/>
<label x="254" y="210.82" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="C6" gate="G$1" pin="2"/>
<wire x1="274.32" y1="213.36" x2="274.32" y2="210.82" width="0.1524" layer="91"/>
<label x="274.32" y="210.82" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="D4" gate="G$1" pin="K"/>
<wire x1="294.64" y1="203.2" x2="294.64" y2="200.66" width="0.1524" layer="91"/>
<label x="294.64" y="200.66" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="U1" gate="G$1" pin="-VIN@2"/>
<wire x1="317.5" y1="213.36" x2="314.96" y2="213.36" width="0.1524" layer="91"/>
<label x="314.96" y="213.36" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="U1" gate="G$1" pin="-VIN@3"/>
<wire x1="317.5" y1="210.82" x2="314.96" y2="210.82" width="0.1524" layer="91"/>
<label x="314.96" y="210.82" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="TP6" gate="G$1" pin="TP"/>
<wire x1="360.68" y1="119.38" x2="360.68" y2="116.84" width="0.1524" layer="91"/>
<label x="360.68" y="116.84" size="1.778" layer="95" rot="R270"/>
</segment>
</net>
<net name="LED_VIN_A" class="0">
<segment>
<pinref part="R2" gate="G$1" pin="2"/>
<pinref part="D4" gate="G$1" pin="A"/>
<wire x1="294.64" y1="228.6" x2="294.64" y2="213.36" width="0.1524" layer="91"/>
</segment>
</net>
<net name="+5V" class="0">
<segment>
<pinref part="U1" gate="G$1" pin="+VOUT"/>
<wire x1="353.06" y1="226.06" x2="355.6" y2="226.06" width="0.1524" layer="91"/>
<label x="355.6" y="226.06" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="C7" gate="G$1" pin="1"/>
<wire x1="370.84" y1="223.52" x2="370.84" y2="226.06" width="0.1524" layer="91"/>
<label x="370.84" y="226.06" size="1.778" layer="95" rot="R90"/>
</segment>
<segment>
<pinref part="D3" gate="G$1" pin="K"/>
<wire x1="386.08" y1="223.52" x2="386.08" y2="226.06" width="0.1524" layer="91"/>
<label x="386.08" y="226.06" size="1.778" layer="95" rot="R90"/>
</segment>
<segment>
<pinref part="C10" gate="G$1" pin="1"/>
<wire x1="162.56" y1="157.48" x2="162.56" y2="160.02" width="0.1524" layer="91"/>
<label x="162.56" y="160.02" size="1.778" layer="95" rot="R90"/>
</segment>
<segment>
<pinref part="U2" gate="G$1" pin="IN"/>
<wire x1="190.5" y1="157.48" x2="187.96" y2="157.48" width="0.1524" layer="91"/>
<label x="187.96" y="157.48" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="U2" gate="G$1" pin="EN"/>
<wire x1="190.5" y1="154.94" x2="187.96" y2="154.94" width="0.1524" layer="91"/>
<label x="187.96" y="154.94" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="FB1" gate="G$1" pin="1"/>
<wire x1="172.72" y1="91.44" x2="170.18" y2="91.44" width="0.1524" layer="91"/>
<label x="170.18" y="91.44" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="R4" gate="G$1" pin="1"/>
<wire x1="294.64" y1="172.72" x2="294.64" y2="175.26" width="0.1524" layer="91"/>
<label x="294.64" y="175.26" size="1.778" layer="95" rot="R90"/>
</segment>
<segment>
<pinref part="TP1" gate="G$1" pin="TP"/>
<wire x1="345.44" y1="154.94" x2="345.44" y2="152.4" width="0.1524" layer="91"/>
<label x="345.44" y="152.4" size="1.778" layer="95" rot="R270"/>
</segment>
</net>
<net name="GND" class="0">
<segment>
<pinref part="U1" gate="G$1" pin="-VOUT"/>
<wire x1="353.06" y1="210.82" x2="355.6" y2="210.82" width="0.1524" layer="91"/>
<label x="355.6" y="210.82" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="C7" gate="G$1" pin="2"/>
<wire x1="370.84" y1="213.36" x2="370.84" y2="210.82" width="0.1524" layer="91"/>
<label x="370.84" y="210.82" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="D3" gate="G$1" pin="A"/>
<wire x1="386.08" y1="213.36" x2="386.08" y2="210.82" width="0.1524" layer="91"/>
<label x="386.08" y="210.82" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="R1" gate="G$1" pin="1"/>
<wire x1="106.68" y1="157.48" x2="106.68" y2="160.02" width="0.1524" layer="91"/>
<label x="106.68" y="160.02" size="1.778" layer="95" rot="R90"/>
</segment>
<segment>
<pinref part="C9" gate="G$1" pin="1"/>
<wire x1="127" y1="157.48" x2="127" y2="160.02" width="0.1524" layer="91"/>
<label x="127" y="160.02" size="1.778" layer="95" rot="R90"/>
</segment>
<segment>
<pinref part="C10" gate="G$1" pin="2"/>
<wire x1="162.56" y1="147.32" x2="162.56" y2="144.78" width="0.1524" layer="91"/>
<label x="162.56" y="144.78" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="U2" gate="G$1" pin="GND"/>
<wire x1="190.5" y1="152.4" x2="187.96" y2="152.4" width="0.1524" layer="91"/>
<label x="187.96" y="152.4" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="C11" gate="G$1" pin="2"/>
<wire x1="243.84" y1="147.32" x2="243.84" y2="144.78" width="0.1524" layer="91"/>
<label x="243.84" y="144.78" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="D5" gate="G$1" pin="K"/>
<wire x1="264.16" y1="132.08" x2="264.16" y2="129.54" width="0.1524" layer="91"/>
<label x="264.16" y="129.54" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="C12" gate="G$1" pin="2"/>
<wire x1="162.56" y1="60.96" x2="162.56" y2="58.42" width="0.1524" layer="91"/>
<label x="162.56" y="58.42" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="U3" gate="G$1" pin="GND"/>
<wire x1="190.5" y1="66.04" x2="187.96" y2="66.04" width="0.1524" layer="91"/>
<label x="187.96" y="66.04" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="C13" gate="G$1" pin="2"/>
<wire x1="243.84" y1="60.96" x2="243.84" y2="58.42" width="0.1524" layer="91"/>
<label x="243.84" y="58.42" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="R5" gate="G$1" pin="2"/>
<wire x1="294.64" y1="121.92" x2="294.64" y2="119.38" width="0.1524" layer="91"/>
<label x="294.64" y="119.38" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="C14" gate="G$1" pin="2"/>
<wire x1="314.96" y1="121.92" x2="314.96" y2="119.38" width="0.1524" layer="91"/>
<label x="314.96" y="119.38" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="TP4" gate="G$1" pin="TP"/>
<wire x1="391.16" y1="154.94" x2="391.16" y2="152.4" width="0.1524" layer="91"/>
<label x="391.16" y="152.4" size="1.778" layer="95" rot="R270"/>
</segment>
</net>
<net name="+3V3" class="0">
<segment>
<pinref part="U2" gate="G$1" pin="OUT"/>
<wire x1="215.9" y1="157.48" x2="218.44" y2="157.48" width="0.1524" layer="91"/>
<label x="218.44" y="157.48" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="C11" gate="G$1" pin="1"/>
<wire x1="243.84" y1="157.48" x2="243.84" y2="160.02" width="0.1524" layer="91"/>
<label x="243.84" y="160.02" size="1.778" layer="95" rot="R90"/>
</segment>
<segment>
<pinref part="R3" gate="G$1" pin="1"/>
<wire x1="264.16" y1="167.64" x2="264.16" y2="170.18" width="0.1524" layer="91"/>
<label x="264.16" y="170.18" size="1.778" layer="95" rot="R90"/>
</segment>
<segment>
<pinref part="TP2" gate="G$1" pin="TP"/>
<wire x1="360.68" y1="154.94" x2="360.68" y2="152.4" width="0.1524" layer="91"/>
<label x="360.68" y="152.4" size="1.778" layer="95" rot="R270"/>
</segment>
</net>
<net name="LED_3V3_A" class="0">
<segment>
<pinref part="R3" gate="G$1" pin="2"/>
<pinref part="D5" gate="G$1" pin="A"/>
<wire x1="264.16" y1="157.48" x2="264.16" y2="142.24" width="0.1524" layer="91"/>
</segment>
</net>
<net name="+5V_A" class="0">
<segment>
<pinref part="FB1" gate="G$1" pin="2"/>
<wire x1="182.88" y1="91.44" x2="185.42" y2="91.44" width="0.1524" layer="91"/>
<label x="185.42" y="91.44" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="C12" gate="G$1" pin="1"/>
<wire x1="162.56" y1="71.12" x2="162.56" y2="73.66" width="0.1524" layer="91"/>
<label x="162.56" y="73.66" size="1.778" layer="95" rot="R90"/>
</segment>
<segment>
<pinref part="U3" gate="G$1" pin="IN"/>
<wire x1="190.5" y1="71.12" x2="187.96" y2="71.12" width="0.1524" layer="91"/>
<label x="187.96" y="71.12" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="U3" gate="G$1" pin="EN"/>
<wire x1="190.5" y1="68.58" x2="187.96" y2="68.58" width="0.1524" layer="91"/>
<label x="187.96" y="68.58" size="1.778" layer="95" rot="R180"/>
</segment>
</net>
<net name="+3V3A" class="0">
<segment>
<pinref part="U3" gate="G$1" pin="OUT"/>
<wire x1="215.9" y1="71.12" x2="218.44" y2="71.12" width="0.1524" layer="91"/>
<label x="218.44" y="71.12" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="C13" gate="G$1" pin="1"/>
<wire x1="243.84" y1="71.12" x2="243.84" y2="73.66" width="0.1524" layer="91"/>
<label x="243.84" y="73.66" size="1.778" layer="95" rot="R90"/>
</segment>
<segment>
<pinref part="TP3" gate="G$1" pin="TP"/>
<wire x1="375.92" y1="154.94" x2="375.92" y2="152.4" width="0.1524" layer="91"/>
<label x="375.92" y="152.4" size="1.778" layer="95" rot="R270"/>
</segment>
</net>
<net name="VMON_5V" class="0">
<segment>
<pinref part="R4" gate="G$1" pin="2"/>
<wire x1="294.64" y1="162.56" x2="294.64" y2="160.02" width="0.1524" layer="91"/>
<label x="294.64" y="160.02" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="R5" gate="G$1" pin="1"/>
<wire x1="294.64" y1="132.08" x2="294.64" y2="134.62" width="0.1524" layer="91"/>
<label x="294.64" y="134.62" size="1.778" layer="95" rot="R90"/>
</segment>
<segment>
<pinref part="C14" gate="G$1" pin="1"/>
<wire x1="314.96" y1="132.08" x2="314.96" y2="134.62" width="0.1524" layer="91"/>
<label x="314.96" y="134.62" size="1.778" layer="95" rot="R90"/>
</segment>
</net>
</nets></sheet>
<sheet><description>Microcontrollore STM32F103RC, clock, SWD, LED diagnostica</description><plain>
<wire x1="12.7" y1="233.68" x2="127" y2="233.68" width="0.1524" layer="97" style="shortdash"/>
<wire x1="127" y1="233.68" x2="127" y2="274.32" width="0.1524" layer="97" style="shortdash"/>
<wire x1="127" y1="274.32" x2="12.7" y2="274.32" width="0.1524" layer="97" style="shortdash"/>
<wire x1="12.7" y1="274.32" x2="12.7" y2="233.68" width="0.1524" layer="97" style="shortdash"/>
<text x="13.97" y="271.52" size="1.778" layer="97">DISACCOPPIAMENTO VDD / VBAT</text>
<wire x1="12.7" y1="182.88" x2="127" y2="182.88" width="0.1524" layer="97" style="shortdash"/>
<wire x1="127" y1="182.88" x2="127" y2="228.6" width="0.1524" layer="97" style="shortdash"/>
<wire x1="127" y1="228.6" x2="12.7" y2="228.6" width="0.1524" layer="97" style="shortdash"/>
<wire x1="12.7" y1="228.6" x2="12.7" y2="182.88" width="0.1524" layer="97" style="shortdash"/>
<text x="13.97" y="225.8" size="1.778" layer="97">VDDA (filtro LC)</text>
<wire x1="12.7" y1="101.6" x2="127" y2="101.6" width="0.1524" layer="97" style="shortdash"/>
<wire x1="127" y1="101.6" x2="127" y2="177.8" width="0.1524" layer="97" style="shortdash"/>
<wire x1="127" y1="177.8" x2="12.7" y2="177.8" width="0.1524" layer="97" style="shortdash"/>
<wire x1="12.7" y1="177.8" x2="12.7" y2="101.6" width="0.1524" layer="97" style="shortdash"/>
<text x="13.97" y="175" size="1.778" layer="97">CLOCK HSE 8 MHz</text>
<wire x1="12.7" y1="50.8" x2="127" y2="50.8" width="0.1524" layer="97" style="shortdash"/>
<wire x1="127" y1="50.8" x2="127" y2="96.52" width="0.1524" layer="97" style="shortdash"/>
<wire x1="127" y1="96.52" x2="12.7" y2="96.52" width="0.1524" layer="97" style="shortdash"/>
<wire x1="12.7" y1="96.52" x2="12.7" y2="50.8" width="0.1524" layer="97" style="shortdash"/>
<text x="13.97" y="93.72" size="1.778" layer="97">RESET / BOOT</text>
<wire x1="299.72" y1="213.36" x2="406.4" y2="213.36" width="0.1524" layer="97" style="shortdash"/>
<wire x1="406.4" y1="213.36" x2="406.4" y2="274.32" width="0.1524" layer="97" style="shortdash"/>
<wire x1="406.4" y1="274.32" x2="299.72" y2="274.32" width="0.1524" layer="97" style="shortdash"/>
<wire x1="299.72" y1="274.32" x2="299.72" y2="213.36" width="0.1524" layer="97" style="shortdash"/>
<text x="300.99" y="271.52" size="1.778" layer="97">DEBUG SWD</text>
<wire x1="299.72" y1="101.6" x2="406.4" y2="101.6" width="0.1524" layer="97" style="shortdash"/>
<wire x1="406.4" y1="101.6" x2="406.4" y2="193.04" width="0.1524" layer="97" style="shortdash"/>
<wire x1="406.4" y1="193.04" x2="299.72" y2="193.04" width="0.1524" layer="97" style="shortdash"/>
<wire x1="299.72" y1="193.04" x2="299.72" y2="101.6" width="0.1524" layer="97" style="shortdash"/>
<text x="300.99" y="190.24" size="1.778" layer="97">LED DIAGNOSTICA (pannello frontale)</text>
<text x="304.8" y="93.98" size="1.8" layer="97">LED: RUN verde (heartbeat 1 Hz), ERR rosso (guasto / watchdog),</text>
<text x="304.8" y="90.424" size="1.8" layer="97">AUDIO giallo (stream I2S attivo), USB blu (enumerato).</text>
<text x="304.8" y="84.328" size="1.8" layer="97">I2S2 master TX: WS=PB12 CK=PB13 SD=PB15 MCK=PC6 (256 fs).</text>
<text x="304.8" y="80.772" size="1.8" layer="97">STM32F101: stesso pin-out LQFP64 ma SENZA I2S e USB.</text>
<text x="304.8" y="77.216" size="1.8" layer="97">Abilitare IWDG e PVD/BOR nel firmware.</text>
</plain><instances>
<instance part="U4" gate="G$1" x="208.28" y="157.48" smashed="yes" rot="R0">
<attribute name="NAME" x="190.5" y="204.2" size="1.778" layer="95"/>
<attribute name="VALUE" x="190.5" y="108.96" size="1.778" layer="96"/>
</instance>
<instance part="C20" gate="G$1" x="30.48" y="254" smashed="yes" rot="R270">
<attribute name="NAME" x="32.48" y="254.6" size="1.778" layer="95"/>
<attribute name="VALUE" x="32.48" y="251.8" size="1.778" layer="96"/>
</instance>
<instance part="C21" gate="G$1" x="45.72" y="254" smashed="yes" rot="R270">
<attribute name="NAME" x="47.72" y="254.6" size="1.778" layer="95"/>
<attribute name="VALUE" x="47.72" y="251.8" size="1.778" layer="96"/>
</instance>
<instance part="C22" gate="G$1" x="60.96" y="254" smashed="yes" rot="R270">
<attribute name="NAME" x="62.96" y="254.6" size="1.778" layer="95"/>
<attribute name="VALUE" x="62.96" y="251.8" size="1.778" layer="96"/>
</instance>
<instance part="C23" gate="G$1" x="76.2" y="254" smashed="yes" rot="R270">
<attribute name="NAME" x="78.2" y="254.6" size="1.778" layer="95"/>
<attribute name="VALUE" x="78.2" y="251.8" size="1.778" layer="96"/>
</instance>
<instance part="C24" gate="G$1" x="91.44" y="254" smashed="yes" rot="R270">
<attribute name="NAME" x="93.44" y="254.6" size="1.778" layer="95"/>
<attribute name="VALUE" x="93.44" y="251.8" size="1.778" layer="96"/>
</instance>
<instance part="C25" gate="G$1" x="106.68" y="254" smashed="yes" rot="R270">
<attribute name="NAME" x="108.68" y="254.6" size="1.778" layer="95"/>
<attribute name="VALUE" x="108.68" y="251.8" size="1.778" layer="96"/>
</instance>
<instance part="FB2" gate="G$1" x="45.72" y="213.36" smashed="yes" rot="R0">
<attribute name="NAME" x="43.18" y="214.96" size="1.778" layer="95"/>
<attribute name="VALUE" x="43.18" y="210.16" size="1.778" layer="96"/>
</instance>
<instance part="C26" gate="G$1" x="71.12" y="203.2" smashed="yes" rot="R270">
<attribute name="NAME" x="73.12" y="203.8" size="1.778" layer="95"/>
<attribute name="VALUE" x="73.12" y="201" size="1.778" layer="96"/>
</instance>
<instance part="C27" gate="G$1" x="86.36" y="203.2" smashed="yes" rot="R270">
<attribute name="NAME" x="88.36" y="203.8" size="1.778" layer="95"/>
<attribute name="VALUE" x="88.36" y="201" size="1.778" layer="96"/>
</instance>
<instance part="Y1" gate="G$1" x="50.8" y="147.32" smashed="yes" rot="R0">
<attribute name="NAME" x="43.18" y="149.82" size="1.778" layer="95"/>
<attribute name="VALUE" x="54.61" y="140.97" size="1.778" layer="96"/>
</instance>
<instance part="C29" gate="G$1" x="30.48" y="121.92" smashed="yes" rot="R270">
<attribute name="NAME" x="32.48" y="122.52" size="1.778" layer="95"/>
<attribute name="VALUE" x="32.48" y="119.72" size="1.778" layer="96"/>
</instance>
<instance part="C30" gate="G$1" x="71.12" y="121.92" smashed="yes" rot="R270">
<attribute name="NAME" x="73.12" y="122.52" size="1.778" layer="95"/>
<attribute name="VALUE" x="73.12" y="119.72" size="1.778" layer="96"/>
</instance>
<instance part="C28" gate="G$1" x="30.48" y="76.2" smashed="yes" rot="R270">
<attribute name="NAME" x="32.48" y="76.8" size="1.778" layer="95"/>
<attribute name="VALUE" x="32.48" y="74" size="1.778" layer="96"/>
</instance>
<instance part="R10" gate="G$1" x="55.88" y="76.2" smashed="yes" rot="R270">
<attribute name="NAME" x="57.88" y="76.8" size="1.778" layer="95"/>
<attribute name="VALUE" x="57.88" y="74" size="1.778" layer="96"/>
</instance>
<instance part="R11" gate="G$1" x="81.28" y="76.2" smashed="yes" rot="R270">
<attribute name="NAME" x="83.28" y="76.8" size="1.778" layer="95"/>
<attribute name="VALUE" x="83.28" y="74" size="1.778" layer="96"/>
</instance>
<instance part="J2" gate="G$1" x="340.36" y="243.84" smashed="yes" rot="R0">
<attribute name="NAME" x="332.74" y="252.46" size="1.778" layer="95"/>
<attribute name="VALUE" x="332.74" y="233.42" size="1.778" layer="96"/>
</instance>
<instance part="R12" gate="G$1" x="314.96" y="162.56" smashed="yes" rot="R270">
<attribute name="NAME" x="316.96" y="163.16" size="1.778" layer="95"/>
<attribute name="VALUE" x="316.96" y="160.36" size="1.778" layer="96"/>
</instance>
<instance part="D10" gate="G$1" x="314.96" y="132.08" smashed="yes" rot="R270">
<attribute name="NAME" x="316.96" y="132.68" size="1.778" layer="95"/>
<attribute name="VALUE" x="316.96" y="129.88" size="1.778" layer="96"/>
</instance>
<instance part="R13" gate="G$1" x="340.36" y="162.56" smashed="yes" rot="R270">
<attribute name="NAME" x="342.36" y="163.16" size="1.778" layer="95"/>
<attribute name="VALUE" x="342.36" y="160.36" size="1.778" layer="96"/>
</instance>
<instance part="D11" gate="G$1" x="340.36" y="132.08" smashed="yes" rot="R270">
<attribute name="NAME" x="342.36" y="132.68" size="1.778" layer="95"/>
<attribute name="VALUE" x="342.36" y="129.88" size="1.778" layer="96"/>
</instance>
<instance part="R14" gate="G$1" x="365.76" y="162.56" smashed="yes" rot="R270">
<attribute name="NAME" x="367.76" y="163.16" size="1.778" layer="95"/>
<attribute name="VALUE" x="367.76" y="160.36" size="1.778" layer="96"/>
</instance>
<instance part="D12" gate="G$1" x="365.76" y="132.08" smashed="yes" rot="R270">
<attribute name="NAME" x="367.76" y="132.68" size="1.778" layer="95"/>
<attribute name="VALUE" x="367.76" y="129.88" size="1.778" layer="96"/>
</instance>
<instance part="R15" gate="G$1" x="391.16" y="162.56" smashed="yes" rot="R270">
<attribute name="NAME" x="393.16" y="163.16" size="1.778" layer="95"/>
<attribute name="VALUE" x="393.16" y="160.36" size="1.778" layer="96"/>
</instance>
<instance part="D13" gate="G$1" x="391.16" y="132.08" smashed="yes" rot="R270">
<attribute name="NAME" x="393.16" y="132.68" size="1.778" layer="95"/>
<attribute name="VALUE" x="393.16" y="129.88" size="1.778" layer="96"/>
</instance>
</instances><busses/><nets>
<net name="+3V3" class="0">
<segment>
<pinref part="U4" gate="G$1" pin="VBAT"/>
<wire x1="185.42" y1="200.66" x2="182.88" y2="200.66" width="0.1524" layer="91"/>
<label x="182.88" y="200.66" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="U4" gate="G$1" pin="VDD@1"/>
<wire x1="185.42" y1="198.12" x2="182.88" y2="198.12" width="0.1524" layer="91"/>
<label x="182.88" y="198.12" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="U4" gate="G$1" pin="VDD@2"/>
<wire x1="185.42" y1="195.58" x2="182.88" y2="195.58" width="0.1524" layer="91"/>
<label x="182.88" y="195.58" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="U4" gate="G$1" pin="VDD@3"/>
<wire x1="185.42" y1="193.04" x2="182.88" y2="193.04" width="0.1524" layer="91"/>
<label x="182.88" y="193.04" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="U4" gate="G$1" pin="VDD@4"/>
<wire x1="185.42" y1="190.5" x2="182.88" y2="190.5" width="0.1524" layer="91"/>
<label x="182.88" y="190.5" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="C20" gate="G$1" pin="1"/>
<wire x1="30.48" y1="259.08" x2="30.48" y2="261.62" width="0.1524" layer="91"/>
<label x="30.48" y="261.62" size="1.778" layer="95" rot="R90"/>
</segment>
<segment>
<pinref part="C21" gate="G$1" pin="1"/>
<wire x1="45.72" y1="259.08" x2="45.72" y2="261.62" width="0.1524" layer="91"/>
<label x="45.72" y="261.62" size="1.778" layer="95" rot="R90"/>
</segment>
<segment>
<pinref part="C22" gate="G$1" pin="1"/>
<wire x1="60.96" y1="259.08" x2="60.96" y2="261.62" width="0.1524" layer="91"/>
<label x="60.96" y="261.62" size="1.778" layer="95" rot="R90"/>
</segment>
<segment>
<pinref part="C23" gate="G$1" pin="1"/>
<wire x1="76.2" y1="259.08" x2="76.2" y2="261.62" width="0.1524" layer="91"/>
<label x="76.2" y="261.62" size="1.778" layer="95" rot="R90"/>
</segment>
<segment>
<pinref part="C24" gate="G$1" pin="1"/>
<wire x1="91.44" y1="259.08" x2="91.44" y2="261.62" width="0.1524" layer="91"/>
<label x="91.44" y="261.62" size="1.778" layer="95" rot="R90"/>
</segment>
<segment>
<pinref part="C25" gate="G$1" pin="1"/>
<wire x1="106.68" y1="259.08" x2="106.68" y2="261.62" width="0.1524" layer="91"/>
<label x="106.68" y="261.62" size="1.778" layer="95" rot="R90"/>
</segment>
<segment>
<pinref part="FB2" gate="G$1" pin="1"/>
<wire x1="40.64" y1="213.36" x2="38.1" y2="213.36" width="0.1524" layer="91"/>
<label x="38.1" y="213.36" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="J2" gate="G$1" pin="VTREF"/>
<wire x1="330.2" y1="248.92" x2="327.66" y2="248.92" width="0.1524" layer="91"/>
<label x="327.66" y="248.92" size="1.778" layer="95" rot="R180"/>
</segment>
</net>
<net name="VDDA" class="0">
<segment>
<pinref part="U4" gate="G$1" pin="VDDA"/>
<wire x1="185.42" y1="187.96" x2="182.88" y2="187.96" width="0.1524" layer="91"/>
<label x="182.88" y="187.96" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="FB2" gate="G$1" pin="2"/>
<wire x1="50.8" y1="213.36" x2="53.34" y2="213.36" width="0.1524" layer="91"/>
<label x="53.34" y="213.36" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="C26" gate="G$1" pin="1"/>
<wire x1="71.12" y1="208.28" x2="71.12" y2="210.82" width="0.1524" layer="91"/>
<label x="71.12" y="210.82" size="1.778" layer="95" rot="R90"/>
</segment>
<segment>
<pinref part="C27" gate="G$1" pin="1"/>
<wire x1="86.36" y1="208.28" x2="86.36" y2="210.82" width="0.1524" layer="91"/>
<label x="86.36" y="210.82" size="1.778" layer="95" rot="R90"/>
</segment>
</net>
<net name="NRST" class="0">
<segment>
<pinref part="U4" gate="G$1" pin="NRST"/>
<wire x1="185.42" y1="182.88" x2="182.88" y2="182.88" width="0.1524" layer="91"/>
<label x="182.88" y="182.88" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="C28" gate="G$1" pin="1"/>
<wire x1="30.48" y1="81.28" x2="30.48" y2="83.82" width="0.1524" layer="91"/>
<label x="30.48" y="83.82" size="1.778" layer="95" rot="R90"/>
</segment>
<segment>
<pinref part="J2" gate="G$1" pin="NRST"/>
<wire x1="350.52" y1="238.76" x2="353.06" y2="238.76" width="0.1524" layer="91"/>
<label x="353.06" y="238.76" size="1.778" layer="95" rot="R0"/>
</segment>
</net>
<net name="BOOT0" class="0">
<segment>
<pinref part="U4" gate="G$1" pin="BOOT0"/>
<wire x1="185.42" y1="180.34" x2="182.88" y2="180.34" width="0.1524" layer="91"/>
<label x="182.88" y="180.34" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="R10" gate="G$1" pin="1"/>
<wire x1="55.88" y1="81.28" x2="55.88" y2="83.82" width="0.1524" layer="91"/>
<label x="55.88" y="83.82" size="1.778" layer="95" rot="R90"/>
</segment>
</net>
<net name="HSE_IN" class="0">
<segment>
<pinref part="U4" gate="G$1" pin="PD0-OSC_IN"/>
<wire x1="185.42" y1="177.8" x2="182.88" y2="177.8" width="0.1524" layer="91"/>
<label x="182.88" y="177.8" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="Y1" gate="G$1" pin="1"/>
<wire x1="43.18" y1="147.32" x2="40.64" y2="147.32" width="0.1524" layer="91"/>
<label x="40.64" y="147.32" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="C29" gate="G$1" pin="1"/>
<wire x1="30.48" y1="127" x2="30.48" y2="129.54" width="0.1524" layer="91"/>
<label x="30.48" y="129.54" size="1.778" layer="95" rot="R90"/>
</segment>
</net>
<net name="HSE_OUT" class="0">
<segment>
<pinref part="U4" gate="G$1" pin="PD1-OSC_OUT"/>
<wire x1="185.42" y1="175.26" x2="182.88" y2="175.26" width="0.1524" layer="91"/>
<label x="182.88" y="175.26" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="Y1" gate="G$1" pin="3"/>
<wire x1="58.42" y1="147.32" x2="60.96" y2="147.32" width="0.1524" layer="91"/>
<label x="60.96" y="147.32" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="C30" gate="G$1" pin="1"/>
<wire x1="71.12" y1="127" x2="71.12" y2="129.54" width="0.1524" layer="91"/>
<label x="71.12" y="129.54" size="1.778" layer="95" rot="R90"/>
</segment>
</net>
<net name="LED_AUDIO" class="0">
<segment>
<pinref part="U4" gate="G$1" pin="PC4"/>
<wire x1="185.42" y1="160.02" x2="182.88" y2="160.02" width="0.1524" layer="91"/>
<label x="182.88" y="160.02" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="R14" gate="G$1" pin="1"/>
<wire x1="365.76" y1="167.64" x2="365.76" y2="170.18" width="0.1524" layer="91"/>
<label x="365.76" y="170.18" size="1.778" layer="95" rot="R90"/>
</segment>
</net>
<net name="LED_USB" class="0">
<segment>
<pinref part="U4" gate="G$1" pin="PC5"/>
<wire x1="185.42" y1="157.48" x2="182.88" y2="157.48" width="0.1524" layer="91"/>
<label x="182.88" y="157.48" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="R15" gate="G$1" pin="1"/>
<wire x1="391.16" y1="167.64" x2="391.16" y2="170.18" width="0.1524" layer="91"/>
<label x="391.16" y="170.18" size="1.778" layer="95" rot="R90"/>
</segment>
</net>
<net name="I2S_MCK" class="0">
<segment>
<pinref part="U4" gate="G$1" pin="PC6"/>
<wire x1="185.42" y1="154.94" x2="182.88" y2="154.94" width="0.1524" layer="91"/>
<label x="182.88" y="154.94" size="1.778" layer="95" rot="R180"/>
</segment>
</net>
<net name="USB_DP_PU" class="0">
<segment>
<pinref part="U4" gate="G$1" pin="PC8"/>
<wire x1="185.42" y1="149.86" x2="182.88" y2="149.86" width="0.1524" layer="91"/>
<label x="182.88" y="149.86" size="1.778" layer="95" rot="R180"/>
</segment>
</net>
<net name="USB_VBUS_DET" class="0">
<segment>
<pinref part="U4" gate="G$1" pin="PC9"/>
<wire x1="185.42" y1="147.32" x2="182.88" y2="147.32" width="0.1524" layer="91"/>
<label x="182.88" y="147.32" size="1.778" layer="95" rot="R180"/>
</segment>
</net>
<net name="DAC_XSMT" class="0">
<segment>
<pinref part="U4" gate="G$1" pin="PC10"/>
<wire x1="185.42" y1="144.78" x2="182.88" y2="144.78" width="0.1524" layer="91"/>
<label x="182.88" y="144.78" size="1.778" layer="95" rot="R180"/>
</segment>
</net>
<net name="GND" class="0">
<segment>
<pinref part="U4" gate="G$1" pin="VSSA"/>
<wire x1="185.42" y1="124.46" x2="182.88" y2="124.46" width="0.1524" layer="91"/>
<label x="182.88" y="124.46" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="U4" gate="G$1" pin="VSS@1"/>
<wire x1="185.42" y1="121.92" x2="182.88" y2="121.92" width="0.1524" layer="91"/>
<label x="182.88" y="121.92" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="U4" gate="G$1" pin="VSS@2"/>
<wire x1="185.42" y1="119.38" x2="182.88" y2="119.38" width="0.1524" layer="91"/>
<label x="182.88" y="119.38" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="U4" gate="G$1" pin="VSS@3"/>
<wire x1="185.42" y1="116.84" x2="182.88" y2="116.84" width="0.1524" layer="91"/>
<label x="182.88" y="116.84" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="U4" gate="G$1" pin="VSS@4"/>
<wire x1="185.42" y1="114.3" x2="182.88" y2="114.3" width="0.1524" layer="91"/>
<label x="182.88" y="114.3" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="C20" gate="G$1" pin="2"/>
<wire x1="30.48" y1="248.92" x2="30.48" y2="246.38" width="0.1524" layer="91"/>
<label x="30.48" y="246.38" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="C21" gate="G$1" pin="2"/>
<wire x1="45.72" y1="248.92" x2="45.72" y2="246.38" width="0.1524" layer="91"/>
<label x="45.72" y="246.38" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="C22" gate="G$1" pin="2"/>
<wire x1="60.96" y1="248.92" x2="60.96" y2="246.38" width="0.1524" layer="91"/>
<label x="60.96" y="246.38" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="C23" gate="G$1" pin="2"/>
<wire x1="76.2" y1="248.92" x2="76.2" y2="246.38" width="0.1524" layer="91"/>
<label x="76.2" y="246.38" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="C24" gate="G$1" pin="2"/>
<wire x1="91.44" y1="248.92" x2="91.44" y2="246.38" width="0.1524" layer="91"/>
<label x="91.44" y="246.38" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="C25" gate="G$1" pin="2"/>
<wire x1="106.68" y1="248.92" x2="106.68" y2="246.38" width="0.1524" layer="91"/>
<label x="106.68" y="246.38" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="C26" gate="G$1" pin="2"/>
<wire x1="71.12" y1="198.12" x2="71.12" y2="195.58" width="0.1524" layer="91"/>
<label x="71.12" y="195.58" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="C27" gate="G$1" pin="2"/>
<wire x1="86.36" y1="198.12" x2="86.36" y2="195.58" width="0.1524" layer="91"/>
<label x="86.36" y="195.58" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="Y1" gate="G$1" pin="GND@2"/>
<wire x1="48.26" y1="139.7" x2="48.26" y2="137.16" width="0.1524" layer="91"/>
<label x="48.26" y="137.16" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="Y1" gate="G$1" pin="GND@4"/>
<wire x1="53.34" y1="139.7" x2="53.34" y2="137.16" width="0.1524" layer="91"/>
<label x="53.34" y="137.16" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="C29" gate="G$1" pin="2"/>
<wire x1="30.48" y1="116.84" x2="30.48" y2="114.3" width="0.1524" layer="91"/>
<label x="30.48" y="114.3" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="C30" gate="G$1" pin="2"/>
<wire x1="71.12" y1="116.84" x2="71.12" y2="114.3" width="0.1524" layer="91"/>
<label x="71.12" y="114.3" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="C28" gate="G$1" pin="2"/>
<wire x1="30.48" y1="71.12" x2="30.48" y2="68.58" width="0.1524" layer="91"/>
<label x="30.48" y="68.58" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="R10" gate="G$1" pin="2"/>
<wire x1="55.88" y1="71.12" x2="55.88" y2="68.58" width="0.1524" layer="91"/>
<label x="55.88" y="68.58" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="R11" gate="G$1" pin="2"/>
<wire x1="81.28" y1="71.12" x2="81.28" y2="68.58" width="0.1524" layer="91"/>
<label x="81.28" y="68.58" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="J2" gate="G$1" pin="GND@3"/>
<wire x1="330.2" y1="246.38" x2="327.66" y2="246.38" width="0.1524" layer="91"/>
<label x="327.66" y="246.38" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="J2" gate="G$1" pin="GND@5"/>
<wire x1="330.2" y1="243.84" x2="327.66" y2="243.84" width="0.1524" layer="91"/>
<label x="327.66" y="243.84" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="J2" gate="G$1" pin="GNDDET"/>
<wire x1="330.2" y1="238.76" x2="327.66" y2="238.76" width="0.1524" layer="91"/>
<label x="327.66" y="238.76" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="D10" gate="G$1" pin="K"/>
<wire x1="314.96" y1="127" x2="314.96" y2="124.46" width="0.1524" layer="91"/>
<label x="314.96" y="124.46" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="D11" gate="G$1" pin="K"/>
<wire x1="340.36" y1="127" x2="340.36" y2="124.46" width="0.1524" layer="91"/>
<label x="340.36" y="124.46" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="D12" gate="G$1" pin="K"/>
<wire x1="365.76" y1="127" x2="365.76" y2="124.46" width="0.1524" layer="91"/>
<label x="365.76" y="124.46" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="D13" gate="G$1" pin="K"/>
<wire x1="391.16" y1="127" x2="391.16" y2="124.46" width="0.1524" layer="91"/>
<label x="391.16" y="124.46" size="1.778" layer="95" rot="R270"/>
</segment>
</net>
<net name="VMON_5V" class="0">
<segment>
<pinref part="U4" gate="G$1" pin="PA0-WKUP"/>
<wire x1="231.14" y1="200.66" x2="233.68" y2="200.66" width="0.1524" layer="91"/>
<label x="233.68" y="200.66" size="1.778" layer="95" rot="R0"/>
</segment>
</net>
<net name="USB_DM" class="0">
<segment>
<pinref part="U4" gate="G$1" pin="PA11-USBDM"/>
<wire x1="231.14" y1="172.72" x2="233.68" y2="172.72" width="0.1524" layer="91"/>
<label x="233.68" y="172.72" size="1.778" layer="95" rot="R0"/>
</segment>
</net>
<net name="USB_DP" class="0">
<segment>
<pinref part="U4" gate="G$1" pin="PA12-USBDP"/>
<wire x1="231.14" y1="170.18" x2="233.68" y2="170.18" width="0.1524" layer="91"/>
<label x="233.68" y="170.18" size="1.778" layer="95" rot="R0"/>
</segment>
</net>
<net name="SWDIO" class="0">
<segment>
<pinref part="U4" gate="G$1" pin="PA13-SWDIO"/>
<wire x1="231.14" y1="167.64" x2="233.68" y2="167.64" width="0.1524" layer="91"/>
<label x="233.68" y="167.64" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="J2" gate="G$1" pin="SWDIO"/>
<wire x1="350.52" y1="248.92" x2="353.06" y2="248.92" width="0.1524" layer="91"/>
<label x="353.06" y="248.92" size="1.778" layer="95" rot="R0"/>
</segment>
</net>
<net name="SWCLK" class="0">
<segment>
<pinref part="U4" gate="G$1" pin="PA14-SWCLK"/>
<wire x1="231.14" y1="165.1" x2="233.68" y2="165.1" width="0.1524" layer="91"/>
<label x="233.68" y="165.1" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="J2" gate="G$1" pin="SWCLK"/>
<wire x1="350.52" y1="246.38" x2="353.06" y2="246.38" width="0.1524" layer="91"/>
<label x="353.06" y="246.38" size="1.778" layer="95" rot="R0"/>
</segment>
</net>
<net name="LED_RUN" class="0">
<segment>
<pinref part="U4" gate="G$1" pin="PB0"/>
<wire x1="231.14" y1="157.48" x2="233.68" y2="157.48" width="0.1524" layer="91"/>
<label x="233.68" y="157.48" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="R12" gate="G$1" pin="1"/>
<wire x1="314.96" y1="167.64" x2="314.96" y2="170.18" width="0.1524" layer="91"/>
<label x="314.96" y="170.18" size="1.778" layer="95" rot="R90"/>
</segment>
</net>
<net name="LED_ERR" class="0">
<segment>
<pinref part="U4" gate="G$1" pin="PB1"/>
<wire x1="231.14" y1="154.94" x2="233.68" y2="154.94" width="0.1524" layer="91"/>
<label x="233.68" y="154.94" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="R13" gate="G$1" pin="1"/>
<wire x1="340.36" y1="167.64" x2="340.36" y2="170.18" width="0.1524" layer="91"/>
<label x="340.36" y="170.18" size="1.778" layer="95" rot="R90"/>
</segment>
</net>
<net name="BOOT1" class="0">
<segment>
<pinref part="U4" gate="G$1" pin="PB2-BOOT1"/>
<wire x1="231.14" y1="152.4" x2="233.68" y2="152.4" width="0.1524" layer="91"/>
<label x="233.68" y="152.4" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="R11" gate="G$1" pin="1"/>
<wire x1="81.28" y1="81.28" x2="81.28" y2="83.82" width="0.1524" layer="91"/>
<label x="81.28" y="83.82" size="1.778" layer="95" rot="R90"/>
</segment>
</net>
<net name="SWO" class="0">
<segment>
<pinref part="U4" gate="G$1" pin="PB3-SWO"/>
<wire x1="231.14" y1="149.86" x2="233.68" y2="149.86" width="0.1524" layer="91"/>
<label x="233.68" y="149.86" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="J2" gate="G$1" pin="SWO"/>
<wire x1="350.52" y1="243.84" x2="353.06" y2="243.84" width="0.1524" layer="91"/>
<label x="353.06" y="243.84" size="1.778" layer="95" rot="R0"/>
</segment>
</net>
<net name="I2S_LRCK" class="0">
<segment>
<pinref part="U4" gate="G$1" pin="PB12-I2S2_WS"/>
<wire x1="231.14" y1="127" x2="233.68" y2="127" width="0.1524" layer="91"/>
<label x="233.68" y="127" size="1.778" layer="95" rot="R0"/>
</segment>
</net>
<net name="I2S_BCK" class="0">
<segment>
<pinref part="U4" gate="G$1" pin="PB13-I2S2_CK"/>
<wire x1="231.14" y1="124.46" x2="233.68" y2="124.46" width="0.1524" layer="91"/>
<label x="233.68" y="124.46" size="1.778" layer="95" rot="R0"/>
</segment>
</net>
<net name="I2S_DATA" class="0">
<segment>
<pinref part="U4" gate="G$1" pin="PB15-I2S2_SD"/>
<wire x1="231.14" y1="119.38" x2="233.68" y2="119.38" width="0.1524" layer="91"/>
<label x="233.68" y="119.38" size="1.778" layer="95" rot="R0"/>
</segment>
</net>
<net name="LED_RUN_A" class="0">
<segment>
<pinref part="R12" gate="G$1" pin="2"/>
<pinref part="D10" gate="G$1" pin="A"/>
<wire x1="314.96" y1="157.48" x2="314.96" y2="137.16" width="0.1524" layer="91"/>
</segment>
</net>
<net name="LED_ERR_A" class="0">
<segment>
<pinref part="R13" gate="G$1" pin="2"/>
<pinref part="D11" gate="G$1" pin="A"/>
<wire x1="340.36" y1="157.48" x2="340.36" y2="137.16" width="0.1524" layer="91"/>
</segment>
</net>
<net name="LED_AUDIO_A" class="0">
<segment>
<pinref part="R14" gate="G$1" pin="2"/>
<pinref part="D12" gate="G$1" pin="A"/>
<wire x1="365.76" y1="157.48" x2="365.76" y2="137.16" width="0.1524" layer="91"/>
</segment>
</net>
<net name="LED_USB_A" class="0">
<segment>
<pinref part="R15" gate="G$1" pin="2"/>
<pinref part="D13" gate="G$1" pin="A"/>
<wire x1="391.16" y1="157.48" x2="391.16" y2="137.16" width="0.1524" layer="91"/>
</segment>
</net>
</nets></sheet>
<sheet><description>DAC audio I2S PCM5102A-Q1 e uscita di linea</description><plain>
<wire x1="12.7" y1="233.68" x2="147.32" y2="233.68" width="0.1524" layer="97" style="shortdash"/>
<wire x1="147.32" y1="233.68" x2="147.32" y2="274.32" width="0.1524" layer="97" style="shortdash"/>
<wire x1="147.32" y1="274.32" x2="12.7" y2="274.32" width="0.1524" layer="97" style="shortdash"/>
<wire x1="12.7" y1="274.32" x2="12.7" y2="233.68" width="0.1524" layer="97" style="shortdash"/>
<text x="13.97" y="271.52" size="1.778" layer="97">DISACCOPPIAMENTO DVDD / AVDD / CPVDD</text>
<wire x1="12.7" y1="106.68" x2="116.84" y2="106.68" width="0.1524" layer="97" style="shortdash"/>
<wire x1="116.84" y1="106.68" x2="116.84" y2="193.04" width="0.1524" layer="97" style="shortdash"/>
<wire x1="116.84" y1="193.04" x2="12.7" y2="193.04" width="0.1524" layer="97" style="shortdash"/>
<wire x1="12.7" y1="193.04" x2="12.7" y2="106.68" width="0.1524" layer="97" style="shortdash"/>
<text x="13.97" y="190.24" size="1.778" layer="97">BUS I2S DA MCU (terminazione serie)</text>
<wire x1="12.7" y1="50.8" x2="157.48" y2="50.8" width="0.1524" layer="97" style="shortdash"/>
<wire x1="157.48" y1="50.8" x2="157.48" y2="101.6" width="0.1524" layer="97" style="shortdash"/>
<wire x1="157.48" y1="101.6" x2="12.7" y2="101.6" width="0.1524" layer="97" style="shortdash"/>
<wire x1="12.7" y1="101.6" x2="12.7" y2="50.8" width="0.1524" layer="97" style="shortdash"/>
<text x="13.97" y="98.8" size="1.778" layer="97">OPZIONI CLOCK / MUTE</text>
<wire x1="264.16" y1="121.92" x2="350.52" y2="121.92" width="0.1524" layer="97" style="shortdash"/>
<wire x1="350.52" y1="121.92" x2="350.52" y2="177.8" width="0.1524" layer="97" style="shortdash"/>
<wire x1="350.52" y1="177.8" x2="264.16" y2="177.8" width="0.1524" layer="97" style="shortdash"/>
<wire x1="264.16" y1="177.8" x2="264.16" y2="121.92" width="0.1524" layer="97" style="shortdash"/>
<text x="265.43" y="175" size="1.778" layer="97">CHARGE PUMP / LDO INTERNO</text>
<wire x1="355.6" y1="121.92" x2="406.4" y2="121.92" width="0.1524" layer="97" style="shortdash"/>
<wire x1="406.4" y1="121.92" x2="406.4" y2="177.8" width="0.1524" layer="97" style="shortdash"/>
<wire x1="406.4" y1="177.8" x2="355.6" y2="177.8" width="0.1524" layer="97" style="shortdash"/>
<wire x1="355.6" y1="177.8" x2="355.6" y2="121.92" width="0.1524" layer="97" style="shortdash"/>
<text x="356.87" y="175" size="1.778" layer="97">CONNETTORE USCITA</text>
<wire x1="264.16" y1="187.96" x2="406.4" y2="187.96" width="0.1524" layer="97" style="shortdash"/>
<wire x1="406.4" y1="187.96" x2="406.4" y2="264.16" width="0.1524" layer="97" style="shortdash"/>
<wire x1="406.4" y1="264.16" x2="264.16" y2="264.16" width="0.1524" layer="97" style="shortdash"/>
<wire x1="264.16" y1="264.16" x2="264.16" y2="187.96" width="0.1524" layer="97" style="shortdash"/>
<text x="265.43" y="261.36" size="1.778" layer="97">FILTRO USCITA + ESD</text>
<text x="167.64" y="101.6" size="1.8" layer="97">Configurazione hardware PCM5102A:</text>
<text x="167.64" y="98.044" size="1.8" layer="97">FMT=0 -&gt; formato I2S, FLT=0 -&gt; filtro FIR normale,</text>
<text x="167.64" y="94.488" size="1.8" layer="97">DEMP=0 -&gt; de-enfasi off, XSMT da MCU (PC10): 0=mute.</text>
<text x="167.64" y="90.932" size="1.8" layer="97">SCK = MCLK 256 fs da PC6 (I2S2_MCK).</text>
<text x="167.64" y="84.836" size="1.8" layer="97">Uscita DirectPath riferita a massa: nessun condensatore</text>
<text x="167.64" y="81.28" size="1.8" layer="97">di disaccoppiamento DC; 2.1 Vrms full scale su &gt;= 1 kohm.</text>
</plain><instances>
<instance part="U5" gate="G$1" x="208.28" y="157.48" smashed="yes" rot="R0">
<attribute name="NAME" x="195.58" y="181.34" size="1.778" layer="95"/>
<attribute name="VALUE" x="195.58" y="131.82" size="1.778" layer="96"/>
</instance>
<instance part="R30" gate="G$1" x="81.28" y="167.64" smashed="yes" rot="R0">
<attribute name="NAME" x="78.74" y="169.24" size="1.778" layer="95"/>
<attribute name="VALUE" x="78.74" y="164.44" size="1.778" layer="96"/>
</instance>
<instance part="R31" gate="G$1" x="81.28" y="152.4" smashed="yes" rot="R0">
<attribute name="NAME" x="78.74" y="154" size="1.778" layer="95"/>
<attribute name="VALUE" x="78.74" y="149.2" size="1.778" layer="96"/>
</instance>
<instance part="R32" gate="G$1" x="81.28" y="137.16" smashed="yes" rot="R0">
<attribute name="NAME" x="78.74" y="138.76" size="1.778" layer="95"/>
<attribute name="VALUE" x="78.74" y="133.96" size="1.778" layer="96"/>
</instance>
<instance part="R33" gate="G$1" x="81.28" y="121.92" smashed="yes" rot="R0">
<attribute name="NAME" x="78.74" y="123.52" size="1.778" layer="95"/>
<attribute name="VALUE" x="78.74" y="118.72" size="1.778" layer="96"/>
</instance>
<instance part="R34" gate="G$1" x="111.76" y="76.2" smashed="yes" rot="R270">
<attribute name="NAME" x="113.76" y="76.8" size="1.778" layer="95"/>
<attribute name="VALUE" x="113.76" y="74" size="1.778" layer="96"/>
</instance>
<instance part="R35" gate="G$1" x="137.16" y="76.2" smashed="yes" rot="R270">
<attribute name="NAME" x="139.16" y="76.8" size="1.778" layer="95"/>
<attribute name="VALUE" x="139.16" y="74" size="1.778" layer="96"/>
</instance>
<instance part="C31" gate="G$1" x="30.48" y="254" smashed="yes" rot="R270">
<attribute name="NAME" x="32.48" y="254.6" size="1.778" layer="95"/>
<attribute name="VALUE" x="32.48" y="251.8" size="1.778" layer="96"/>
</instance>
<instance part="C32" gate="G$1" x="45.72" y="254" smashed="yes" rot="R270">
<attribute name="NAME" x="47.72" y="254.6" size="1.778" layer="95"/>
<attribute name="VALUE" x="47.72" y="251.8" size="1.778" layer="96"/>
</instance>
<instance part="C33" gate="G$1" x="71.12" y="254" smashed="yes" rot="R270">
<attribute name="NAME" x="73.12" y="254.6" size="1.778" layer="95"/>
<attribute name="VALUE" x="73.12" y="251.8" size="1.778" layer="96"/>
</instance>
<instance part="C34" gate="G$1" x="86.36" y="254" smashed="yes" rot="R270">
<attribute name="NAME" x="88.36" y="254.6" size="1.778" layer="95"/>
<attribute name="VALUE" x="88.36" y="251.8" size="1.778" layer="96"/>
</instance>
<instance part="C35" gate="G$1" x="111.76" y="254" smashed="yes" rot="R270">
<attribute name="NAME" x="113.76" y="254.6" size="1.778" layer="95"/>
<attribute name="VALUE" x="113.76" y="251.8" size="1.778" layer="96"/>
</instance>
<instance part="C36" gate="G$1" x="127" y="254" smashed="yes" rot="R270">
<attribute name="NAME" x="129" y="254.6" size="1.778" layer="95"/>
<attribute name="VALUE" x="129" y="251.8" size="1.778" layer="96"/>
</instance>
<instance part="C37" gate="G$1" x="294.64" y="152.4" smashed="yes" rot="R270">
<attribute name="NAME" x="296.64" y="153" size="1.778" layer="95"/>
<attribute name="VALUE" x="296.64" y="150.2" size="1.778" layer="96"/>
</instance>
<instance part="C38" gate="G$1" x="314.96" y="152.4" smashed="yes" rot="R270">
<attribute name="NAME" x="316.96" y="153" size="1.778" layer="95"/>
<attribute name="VALUE" x="316.96" y="150.2" size="1.778" layer="96"/>
</instance>
<instance part="C39" gate="G$1" x="335.28" y="152.4" smashed="yes" rot="R270">
<attribute name="NAME" x="337.28" y="153" size="1.778" layer="95"/>
<attribute name="VALUE" x="337.28" y="150.2" size="1.778" layer="96"/>
</instance>
<instance part="R36" gate="G$1" x="284.48" y="228.6" smashed="yes" rot="R0">
<attribute name="NAME" x="281.94" y="230.2" size="1.778" layer="95"/>
<attribute name="VALUE" x="281.94" y="225.4" size="1.778" layer="96"/>
</instance>
<instance part="R37" gate="G$1" x="284.48" y="203.2" smashed="yes" rot="R0">
<attribute name="NAME" x="281.94" y="204.8" size="1.778" layer="95"/>
<attribute name="VALUE" x="281.94" y="200" size="1.778" layer="96"/>
</instance>
<instance part="C40" gate="G$1" x="304.8" y="233.68" smashed="yes" rot="R270">
<attribute name="NAME" x="306.8" y="234.28" size="1.778" layer="95"/>
<attribute name="VALUE" x="306.8" y="231.48" size="1.778" layer="96"/>
</instance>
<instance part="C41" gate="G$1" x="325.12" y="233.68" smashed="yes" rot="R270">
<attribute name="NAME" x="327.12" y="234.28" size="1.778" layer="95"/>
<attribute name="VALUE" x="327.12" y="231.48" size="1.778" layer="96"/>
</instance>
<instance part="D30" gate="G$1" x="345.44" y="233.68" smashed="yes" rot="R90">
<attribute name="NAME" x="347.44" y="234.28" size="1.778" layer="95"/>
<attribute name="VALUE" x="347.44" y="231.48" size="1.778" layer="96"/>
</instance>
<instance part="D31" gate="G$1" x="370.84" y="233.68" smashed="yes" rot="R90">
<attribute name="NAME" x="372.84" y="234.28" size="1.778" layer="95"/>
<attribute name="VALUE" x="372.84" y="231.48" size="1.778" layer="96"/>
</instance>
<instance part="J3" gate="G$1" x="386.08" y="152.4" smashed="yes" rot="R0">
<attribute name="NAME" x="381" y="158.48" size="1.778" layer="95"/>
<attribute name="VALUE" x="381" y="144.52" size="1.778" layer="96"/>
</instance>
</instances><busses/><nets>
<net name="+3V3" class="0">
<segment>
<pinref part="U5" gate="G$1" pin="DVDD"/>
<wire x1="190.5" y1="177.8" x2="187.96" y2="177.8" width="0.1524" layer="91"/>
<label x="187.96" y="177.8" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="C31" gate="G$1" pin="1"/>
<wire x1="30.48" y1="259.08" x2="30.48" y2="261.62" width="0.1524" layer="91"/>
<label x="30.48" y="261.62" size="1.778" layer="95" rot="R90"/>
</segment>
<segment>
<pinref part="C32" gate="G$1" pin="1"/>
<wire x1="45.72" y1="259.08" x2="45.72" y2="261.62" width="0.1524" layer="91"/>
<label x="45.72" y="261.62" size="1.778" layer="95" rot="R90"/>
</segment>
</net>
<net name="+3V3A" class="0">
<segment>
<pinref part="U5" gate="G$1" pin="AVDD"/>
<wire x1="190.5" y1="175.26" x2="187.96" y2="175.26" width="0.1524" layer="91"/>
<label x="187.96" y="175.26" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="U5" gate="G$1" pin="CPVDD"/>
<wire x1="190.5" y1="172.72" x2="187.96" y2="172.72" width="0.1524" layer="91"/>
<label x="187.96" y="172.72" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="C33" gate="G$1" pin="1"/>
<wire x1="71.12" y1="259.08" x2="71.12" y2="261.62" width="0.1524" layer="91"/>
<label x="71.12" y="261.62" size="1.778" layer="95" rot="R90"/>
</segment>
<segment>
<pinref part="C34" gate="G$1" pin="1"/>
<wire x1="86.36" y1="259.08" x2="86.36" y2="261.62" width="0.1524" layer="91"/>
<label x="86.36" y="261.62" size="1.778" layer="95" rot="R90"/>
</segment>
<segment>
<pinref part="C35" gate="G$1" pin="1"/>
<wire x1="111.76" y1="259.08" x2="111.76" y2="261.62" width="0.1524" layer="91"/>
<label x="111.76" y="261.62" size="1.778" layer="95" rot="R90"/>
</segment>
<segment>
<pinref part="C36" gate="G$1" pin="1"/>
<wire x1="127" y1="259.08" x2="127" y2="261.62" width="0.1524" layer="91"/>
<label x="127" y="261.62" size="1.778" layer="95" rot="R90"/>
</segment>
</net>
<net name="DAC_SCK" class="0">
<segment>
<pinref part="U5" gate="G$1" pin="SCK"/>
<wire x1="190.5" y1="167.64" x2="187.96" y2="167.64" width="0.1524" layer="91"/>
<label x="187.96" y="167.64" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="R30" gate="G$1" pin="2"/>
<wire x1="86.36" y1="167.64" x2="88.9" y2="167.64" width="0.1524" layer="91"/>
<label x="88.9" y="167.64" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="R34" gate="G$1" pin="1"/>
<wire x1="111.76" y1="81.28" x2="111.76" y2="83.82" width="0.1524" layer="91"/>
<label x="111.76" y="83.82" size="1.778" layer="95" rot="R90"/>
</segment>
</net>
<net name="DAC_BCK" class="0">
<segment>
<pinref part="U5" gate="G$1" pin="BCK"/>
<wire x1="190.5" y1="165.1" x2="187.96" y2="165.1" width="0.1524" layer="91"/>
<label x="187.96" y="165.1" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="R31" gate="G$1" pin="2"/>
<wire x1="86.36" y1="152.4" x2="88.9" y2="152.4" width="0.1524" layer="91"/>
<label x="88.9" y="152.4" size="1.778" layer="95" rot="R0"/>
</segment>
</net>
<net name="DAC_LRCK" class="0">
<segment>
<pinref part="U5" gate="G$1" pin="LRCK"/>
<wire x1="190.5" y1="162.56" x2="187.96" y2="162.56" width="0.1524" layer="91"/>
<label x="187.96" y="162.56" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="R32" gate="G$1" pin="2"/>
<wire x1="86.36" y1="137.16" x2="88.9" y2="137.16" width="0.1524" layer="91"/>
<label x="88.9" y="137.16" size="1.778" layer="95" rot="R0"/>
</segment>
</net>
<net name="DAC_DIN" class="0">
<segment>
<pinref part="U5" gate="G$1" pin="DIN"/>
<wire x1="190.5" y1="160.02" x2="187.96" y2="160.02" width="0.1524" layer="91"/>
<label x="187.96" y="160.02" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="R33" gate="G$1" pin="2"/>
<wire x1="86.36" y1="121.92" x2="88.9" y2="121.92" width="0.1524" layer="91"/>
<label x="88.9" y="121.92" size="1.778" layer="95" rot="R0"/>
</segment>
</net>
<net name="DAC_XSMT" class="0">
<segment>
<pinref part="U5" gate="G$1" pin="XSMT"/>
<wire x1="190.5" y1="154.94" x2="187.96" y2="154.94" width="0.1524" layer="91"/>
<label x="187.96" y="154.94" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="R35" gate="G$1" pin="1"/>
<wire x1="137.16" y1="81.28" x2="137.16" y2="83.82" width="0.1524" layer="91"/>
<label x="137.16" y="83.82" size="1.778" layer="95" rot="R90"/>
</segment>
</net>
<net name="GND" class="0">
<segment>
<pinref part="U5" gate="G$1" pin="FMT"/>
<wire x1="190.5" y1="152.4" x2="187.96" y2="152.4" width="0.1524" layer="91"/>
<label x="187.96" y="152.4" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="U5" gate="G$1" pin="FLT"/>
<wire x1="190.5" y1="149.86" x2="187.96" y2="149.86" width="0.1524" layer="91"/>
<label x="187.96" y="149.86" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="U5" gate="G$1" pin="DEMP"/>
<wire x1="190.5" y1="147.32" x2="187.96" y2="147.32" width="0.1524" layer="91"/>
<label x="187.96" y="147.32" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="U5" gate="G$1" pin="DGND"/>
<wire x1="190.5" y1="142.24" x2="187.96" y2="142.24" width="0.1524" layer="91"/>
<label x="187.96" y="142.24" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="U5" gate="G$1" pin="AGND"/>
<wire x1="190.5" y1="139.7" x2="187.96" y2="139.7" width="0.1524" layer="91"/>
<label x="187.96" y="139.7" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="U5" gate="G$1" pin="CPGND"/>
<wire x1="190.5" y1="137.16" x2="187.96" y2="137.16" width="0.1524" layer="91"/>
<label x="187.96" y="137.16" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="R34" gate="G$1" pin="2"/>
<wire x1="111.76" y1="71.12" x2="111.76" y2="68.58" width="0.1524" layer="91"/>
<label x="111.76" y="68.58" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="R35" gate="G$1" pin="2"/>
<wire x1="137.16" y1="71.12" x2="137.16" y2="68.58" width="0.1524" layer="91"/>
<label x="137.16" y="68.58" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="C31" gate="G$1" pin="2"/>
<wire x1="30.48" y1="248.92" x2="30.48" y2="246.38" width="0.1524" layer="91"/>
<label x="30.48" y="246.38" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="C32" gate="G$1" pin="2"/>
<wire x1="45.72" y1="248.92" x2="45.72" y2="246.38" width="0.1524" layer="91"/>
<label x="45.72" y="246.38" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="C33" gate="G$1" pin="2"/>
<wire x1="71.12" y1="248.92" x2="71.12" y2="246.38" width="0.1524" layer="91"/>
<label x="71.12" y="246.38" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="C34" gate="G$1" pin="2"/>
<wire x1="86.36" y1="248.92" x2="86.36" y2="246.38" width="0.1524" layer="91"/>
<label x="86.36" y="246.38" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="C35" gate="G$1" pin="2"/>
<wire x1="111.76" y1="248.92" x2="111.76" y2="246.38" width="0.1524" layer="91"/>
<label x="111.76" y="246.38" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="C36" gate="G$1" pin="2"/>
<wire x1="127" y1="248.92" x2="127" y2="246.38" width="0.1524" layer="91"/>
<label x="127" y="246.38" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="C38" gate="G$1" pin="2"/>
<wire x1="314.96" y1="147.32" x2="314.96" y2="144.78" width="0.1524" layer="91"/>
<label x="314.96" y="144.78" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="C39" gate="G$1" pin="2"/>
<wire x1="335.28" y1="147.32" x2="335.28" y2="144.78" width="0.1524" layer="91"/>
<label x="335.28" y="144.78" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="C40" gate="G$1" pin="2"/>
<wire x1="304.8" y1="228.6" x2="304.8" y2="226.06" width="0.1524" layer="91"/>
<label x="304.8" y="226.06" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="C41" gate="G$1" pin="2"/>
<wire x1="325.12" y1="228.6" x2="325.12" y2="226.06" width="0.1524" layer="91"/>
<label x="325.12" y="226.06" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="D30" gate="G$1" pin="1"/>
<wire x1="345.44" y1="228.6" x2="345.44" y2="226.06" width="0.1524" layer="91"/>
<label x="345.44" y="226.06" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="D31" gate="G$1" pin="1"/>
<wire x1="370.84" y1="228.6" x2="370.84" y2="226.06" width="0.1524" layer="91"/>
<label x="370.84" y="226.06" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="J3" gate="G$1" pin="GND"/>
<wire x1="378.46" y1="152.4" x2="375.92" y2="152.4" width="0.1524" layer="91"/>
<label x="375.92" y="152.4" size="1.778" layer="95" rot="R180"/>
</segment>
</net>
<net name="DAC_OUTL" class="0">
<segment>
<pinref part="U5" gate="G$1" pin="OUTL"/>
<wire x1="226.06" y1="177.8" x2="228.6" y2="177.8" width="0.1524" layer="91"/>
<label x="228.6" y="177.8" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="R36" gate="G$1" pin="1"/>
<wire x1="279.4" y1="228.6" x2="276.86" y2="228.6" width="0.1524" layer="91"/>
<label x="276.86" y="228.6" size="1.778" layer="95" rot="R180"/>
</segment>
</net>
<net name="DAC_OUTR" class="0">
<segment>
<pinref part="U5" gate="G$1" pin="OUTR"/>
<wire x1="226.06" y1="175.26" x2="228.6" y2="175.26" width="0.1524" layer="91"/>
<label x="228.6" y="175.26" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="R37" gate="G$1" pin="1"/>
<wire x1="279.4" y1="203.2" x2="276.86" y2="203.2" width="0.1524" layer="91"/>
<label x="276.86" y="203.2" size="1.778" layer="95" rot="R180"/>
</segment>
</net>
<net name="DAC_CAPP" class="0">
<segment>
<pinref part="U5" gate="G$1" pin="CAPP"/>
<wire x1="226.06" y1="170.18" x2="228.6" y2="170.18" width="0.1524" layer="91"/>
<label x="228.6" y="170.18" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="C37" gate="G$1" pin="1"/>
<wire x1="294.64" y1="157.48" x2="294.64" y2="160.02" width="0.1524" layer="91"/>
<label x="294.64" y="160.02" size="1.778" layer="95" rot="R90"/>
</segment>
</net>
<net name="DAC_CAPM" class="0">
<segment>
<pinref part="U5" gate="G$1" pin="CAPM"/>
<wire x1="226.06" y1="167.64" x2="228.6" y2="167.64" width="0.1524" layer="91"/>
<label x="228.6" y="167.64" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="C37" gate="G$1" pin="2"/>
<wire x1="294.64" y1="147.32" x2="294.64" y2="144.78" width="0.1524" layer="91"/>
<label x="294.64" y="144.78" size="1.778" layer="95" rot="R270"/>
</segment>
</net>
<net name="DAC_VNEG" class="0">
<segment>
<pinref part="U5" gate="G$1" pin="VNEG"/>
<wire x1="226.06" y1="165.1" x2="228.6" y2="165.1" width="0.1524" layer="91"/>
<label x="228.6" y="165.1" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="C38" gate="G$1" pin="1"/>
<wire x1="314.96" y1="157.48" x2="314.96" y2="160.02" width="0.1524" layer="91"/>
<label x="314.96" y="160.02" size="1.778" layer="95" rot="R90"/>
</segment>
</net>
<net name="DAC_LDOO" class="0">
<segment>
<pinref part="U5" gate="G$1" pin="LDOO"/>
<wire x1="226.06" y1="160.02" x2="228.6" y2="160.02" width="0.1524" layer="91"/>
<label x="228.6" y="160.02" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="C39" gate="G$1" pin="1"/>
<wire x1="335.28" y1="157.48" x2="335.28" y2="160.02" width="0.1524" layer="91"/>
<label x="335.28" y="160.02" size="1.778" layer="95" rot="R90"/>
</segment>
</net>
<net name="I2S_MCK" class="0">
<segment>
<pinref part="R30" gate="G$1" pin="1"/>
<wire x1="76.2" y1="167.64" x2="73.66" y2="167.64" width="0.1524" layer="91"/>
<label x="73.66" y="167.64" size="1.778" layer="95" rot="R180"/>
</segment>
</net>
<net name="I2S_BCK" class="0">
<segment>
<pinref part="R31" gate="G$1" pin="1"/>
<wire x1="76.2" y1="152.4" x2="73.66" y2="152.4" width="0.1524" layer="91"/>
<label x="73.66" y="152.4" size="1.778" layer="95" rot="R180"/>
</segment>
</net>
<net name="I2S_LRCK" class="0">
<segment>
<pinref part="R32" gate="G$1" pin="1"/>
<wire x1="76.2" y1="137.16" x2="73.66" y2="137.16" width="0.1524" layer="91"/>
<label x="73.66" y="137.16" size="1.778" layer="95" rot="R180"/>
</segment>
</net>
<net name="I2S_DATA" class="0">
<segment>
<pinref part="R33" gate="G$1" pin="1"/>
<wire x1="76.2" y1="121.92" x2="73.66" y2="121.92" width="0.1524" layer="91"/>
<label x="73.66" y="121.92" size="1.778" layer="95" rot="R180"/>
</segment>
</net>
<net name="AOUT_L" class="0">
<segment>
<pinref part="R36" gate="G$1" pin="2"/>
<wire x1="289.56" y1="228.6" x2="292.1" y2="228.6" width="0.1524" layer="91"/>
<label x="292.1" y="228.6" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="C40" gate="G$1" pin="1"/>
<wire x1="304.8" y1="238.76" x2="304.8" y2="241.3" width="0.1524" layer="91"/>
<label x="304.8" y="241.3" size="1.778" layer="95" rot="R90"/>
</segment>
<segment>
<pinref part="D30" gate="G$1" pin="2"/>
<wire x1="345.44" y1="238.76" x2="345.44" y2="241.3" width="0.1524" layer="91"/>
<label x="345.44" y="241.3" size="1.778" layer="95" rot="R90"/>
</segment>
<segment>
<pinref part="J3" gate="G$1" pin="L"/>
<wire x1="378.46" y1="154.94" x2="375.92" y2="154.94" width="0.1524" layer="91"/>
<label x="375.92" y="154.94" size="1.778" layer="95" rot="R180"/>
</segment>
</net>
<net name="AOUT_R" class="0">
<segment>
<pinref part="R37" gate="G$1" pin="2"/>
<wire x1="289.56" y1="203.2" x2="292.1" y2="203.2" width="0.1524" layer="91"/>
<label x="292.1" y="203.2" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="C41" gate="G$1" pin="1"/>
<wire x1="325.12" y1="238.76" x2="325.12" y2="241.3" width="0.1524" layer="91"/>
<label x="325.12" y="241.3" size="1.778" layer="95" rot="R90"/>
</segment>
<segment>
<pinref part="D31" gate="G$1" pin="2"/>
<wire x1="370.84" y1="238.76" x2="370.84" y2="241.3" width="0.1524" layer="91"/>
<label x="370.84" y="241.3" size="1.778" layer="95" rot="R90"/>
</segment>
<segment>
<pinref part="J3" gate="G$1" pin="R"/>
<wire x1="378.46" y1="149.86" x2="375.92" y2="149.86" width="0.1524" layer="91"/>
<label x="375.92" y="149.86" size="1.778" layer="95" rot="R180"/>
</segment>
</net>
</nets></sheet>
<sheet><description>Interfaccia USB 2.0 Full-Speed (porta di manutenzione)</description><plain>
<wire x1="12.7" y1="142.24" x2="355.6" y2="142.24" width="0.1524" layer="97" style="shortdash"/>
<wire x1="355.6" y1="142.24" x2="355.6" y2="233.68" width="0.1524" layer="97" style="shortdash"/>
<wire x1="355.6" y1="233.68" x2="12.7" y2="233.68" width="0.1524" layer="97" style="shortdash"/>
<wire x1="12.7" y1="233.68" x2="12.7" y2="142.24" width="0.1524" layer="97" style="shortdash"/>
<text x="13.97" y="230.88" size="1.778" layer="97">USB 2.0 FS: connettore -&gt; ESD -&gt; CMC -&gt; 22 ohm -&gt; MCU (PA11/PA12)</text>
<wire x1="12.7" y1="30.48" x2="91.44" y2="30.48" width="0.1524" layer="97" style="shortdash"/>
<wire x1="91.44" y1="30.48" x2="91.44" y2="132.08" width="0.1524" layer="97" style="shortdash"/>
<wire x1="91.44" y1="132.08" x2="12.7" y2="132.08" width="0.1524" layer="97" style="shortdash"/>
<wire x1="12.7" y1="132.08" x2="12.7" y2="30.48" width="0.1524" layer="97" style="shortdash"/>
<text x="13.97" y="129.28" size="1.778" layer="97">SCHERMO</text>
<wire x1="101.6" y1="30.48" x2="213.36" y2="30.48" width="0.1524" layer="97" style="shortdash"/>
<wire x1="213.36" y1="30.48" x2="213.36" y2="132.08" width="0.1524" layer="97" style="shortdash"/>
<wire x1="213.36" y1="132.08" x2="101.6" y2="132.08" width="0.1524" layer="97" style="shortdash"/>
<wire x1="101.6" y1="132.08" x2="101.6" y2="30.48" width="0.1524" layer="97" style="shortdash"/>
<text x="102.87" y="129.28" size="1.778" layer="97">RILEVAMENTO VBUS (PC9, 5V tolerant)</text>
<text x="228.6" y="127" size="1.8" layer="97">Dispositivo self-powered: VBUS usato solo per il rilevamento</text>
<text x="228.6" y="123.444" size="1.8" layer="97">del PC (divisore 22k/33k -&gt; 3.0 V su PC9).</text>
<text x="228.6" y="117.348" size="1.8" layer="97">Massa USB = massa logica, gia' isolata dalla batteria del</text>
<text x="228.6" y="113.792" size="1.8" layer="97">veicolo dal DC/DC U1. Se serve isolare anche il PC:</text>
<text x="228.6" y="110.236" size="1.8" layer="97">inserire isolatore USB (es. ADuM3160) tra L2 e R40/R41.</text>
<text x="228.6" y="104.14" size="1.8" layer="97">Layout: coppia differenziale 90 ohm, stub minimi.</text>
</plain><instances>
<instance part="J4" gate="G$1" x="35.56" y="182.88" smashed="yes" rot="R0">
<attribute name="NAME" x="27.94" y="194.04" size="1.778" layer="95"/>
<attribute name="VALUE" x="27.94" y="169.92" size="1.778" layer="96"/>
</instance>
<instance part="U6" gate="G$1" x="121.92" y="182.88" smashed="yes" rot="R0">
<attribute name="NAME" x="114.3" y="188.96" size="1.778" layer="95"/>
<attribute name="VALUE" x="114.3" y="175" size="1.778" layer="96"/>
</instance>
<instance part="L2" gate="G$1" x="198.12" y="185.42" smashed="yes" rot="R0">
<attribute name="NAME" x="190.5" y="192.024" size="1.778" layer="95"/>
<attribute name="VALUE" x="190.5" y="177.292" size="1.778" layer="96"/>
</instance>
<instance part="R40" gate="G$1" x="254" y="193.04" smashed="yes" rot="R0">
<attribute name="NAME" x="251.46" y="194.64" size="1.778" layer="95"/>
<attribute name="VALUE" x="251.46" y="189.84" size="1.778" layer="96"/>
</instance>
<instance part="R41" gate="G$1" x="254" y="177.8" smashed="yes" rot="R0">
<attribute name="NAME" x="251.46" y="179.4" size="1.778" layer="95"/>
<attribute name="VALUE" x="251.46" y="174.6" size="1.778" layer="96"/>
</instance>
<instance part="R42" gate="G$1" x="314.96" y="182.88" smashed="yes" rot="R270">
<attribute name="NAME" x="316.96" y="183.48" size="1.778" layer="95"/>
<attribute name="VALUE" x="316.96" y="180.68" size="1.778" layer="96"/>
</instance>
<instance part="R43" gate="G$1" x="152.4" y="106.68" smashed="yes" rot="R270">
<attribute name="NAME" x="154.4" y="107.28" size="1.778" layer="95"/>
<attribute name="VALUE" x="154.4" y="104.48" size="1.778" layer="96"/>
</instance>
<instance part="R44" gate="G$1" x="152.4" y="50.8" smashed="yes" rot="R270">
<attribute name="NAME" x="154.4" y="51.4" size="1.778" layer="95"/>
<attribute name="VALUE" x="154.4" y="48.6" size="1.778" layer="96"/>
</instance>
<instance part="C42" gate="G$1" x="177.8" y="50.8" smashed="yes" rot="R270">
<attribute name="NAME" x="179.8" y="51.4" size="1.778" layer="95"/>
<attribute name="VALUE" x="179.8" y="48.6" size="1.778" layer="96"/>
</instance>
<instance part="C43" gate="G$1" x="121.92" y="91.44" smashed="yes" rot="R270">
<attribute name="NAME" x="123.92" y="92.04" size="1.778" layer="95"/>
<attribute name="VALUE" x="123.92" y="89.24" size="1.778" layer="96"/>
</instance>
<instance part="R45" gate="G$1" x="35.56" y="91.44" smashed="yes" rot="R270">
<attribute name="NAME" x="37.56" y="92.04" size="1.778" layer="95"/>
<attribute name="VALUE" x="37.56" y="89.24" size="1.778" layer="96"/>
</instance>
<instance part="C44" gate="G$1" x="60.96" y="91.44" smashed="yes" rot="R270">
<attribute name="NAME" x="62.96" y="92.04" size="1.778" layer="95"/>
<attribute name="VALUE" x="62.96" y="89.24" size="1.778" layer="96"/>
</instance>
</instances><busses/><nets>
<net name="USB_VBUS" class="0">
<segment>
<pinref part="J4" gate="G$1" pin="VBUS"/>
<wire x1="45.72" y1="190.5" x2="48.26" y2="190.5" width="0.1524" layer="91"/>
<label x="48.26" y="190.5" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="U6" gate="G$1" pin="VBUS"/>
<wire x1="134.62" y1="180.34" x2="137.16" y2="180.34" width="0.1524" layer="91"/>
<label x="137.16" y="180.34" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="R43" gate="G$1" pin="1"/>
<wire x1="152.4" y1="111.76" x2="152.4" y2="114.3" width="0.1524" layer="91"/>
<label x="152.4" y="114.3" size="1.778" layer="95" rot="R90"/>
</segment>
<segment>
<pinref part="C43" gate="G$1" pin="1"/>
<wire x1="121.92" y1="96.52" x2="121.92" y2="99.06" width="0.1524" layer="91"/>
<label x="121.92" y="99.06" size="1.778" layer="95" rot="R90"/>
</segment>
</net>
<net name="USB_DM_C" class="0">
<segment>
<pinref part="J4" gate="G$1" pin="D-"/>
<wire x1="45.72" y1="187.96" x2="48.26" y2="187.96" width="0.1524" layer="91"/>
<label x="48.26" y="187.96" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="U6" gate="G$1" pin="I/O1@1"/>
<wire x1="109.22" y1="185.42" x2="106.68" y2="185.42" width="0.1524" layer="91"/>
<label x="106.68" y="185.42" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="U6" gate="G$1" pin="I/O1@6"/>
<wire x1="134.62" y1="185.42" x2="137.16" y2="185.42" width="0.1524" layer="91"/>
<label x="137.16" y="185.42" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="L2" gate="G$1" pin="1"/>
<wire x1="187.96" y1="187.96" x2="185.42" y2="187.96" width="0.1524" layer="91"/>
<label x="185.42" y="187.96" size="1.778" layer="95" rot="R180"/>
</segment>
</net>
<net name="USB_DP_C" class="0">
<segment>
<pinref part="J4" gate="G$1" pin="D+"/>
<wire x1="45.72" y1="185.42" x2="48.26" y2="185.42" width="0.1524" layer="91"/>
<label x="48.26" y="185.42" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="U6" gate="G$1" pin="I/O2@3"/>
<wire x1="109.22" y1="182.88" x2="106.68" y2="182.88" width="0.1524" layer="91"/>
<label x="106.68" y="182.88" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="U6" gate="G$1" pin="I/O2@4"/>
<wire x1="134.62" y1="182.88" x2="137.16" y2="182.88" width="0.1524" layer="91"/>
<label x="137.16" y="182.88" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="L2" gate="G$1" pin="2"/>
<wire x1="187.96" y1="182.88" x2="185.42" y2="182.88" width="0.1524" layer="91"/>
<label x="185.42" y="182.88" size="1.778" layer="95" rot="R180"/>
</segment>
</net>
<net name="GND" class="0">
<segment>
<pinref part="J4" gate="G$1" pin="GND"/>
<wire x1="45.72" y1="182.88" x2="48.26" y2="182.88" width="0.1524" layer="91"/>
<label x="48.26" y="182.88" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="U6" gate="G$1" pin="GND"/>
<wire x1="109.22" y1="180.34" x2="106.68" y2="180.34" width="0.1524" layer="91"/>
<label x="106.68" y="180.34" size="1.778" layer="95" rot="R180"/>
</segment>
<segment>
<pinref part="R44" gate="G$1" pin="2"/>
<wire x1="152.4" y1="45.72" x2="152.4" y2="43.18" width="0.1524" layer="91"/>
<label x="152.4" y="43.18" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="C42" gate="G$1" pin="2"/>
<wire x1="177.8" y1="45.72" x2="177.8" y2="43.18" width="0.1524" layer="91"/>
<label x="177.8" y="43.18" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="C43" gate="G$1" pin="2"/>
<wire x1="121.92" y1="86.36" x2="121.92" y2="83.82" width="0.1524" layer="91"/>
<label x="121.92" y="83.82" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="R45" gate="G$1" pin="2"/>
<wire x1="35.56" y1="86.36" x2="35.56" y2="83.82" width="0.1524" layer="91"/>
<label x="35.56" y="83.82" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="C44" gate="G$1" pin="2"/>
<wire x1="60.96" y1="86.36" x2="60.96" y2="83.82" width="0.1524" layer="91"/>
<label x="60.96" y="83.82" size="1.778" layer="95" rot="R270"/>
</segment>
</net>
<net name="USB_SHIELD" class="0">
<segment>
<pinref part="J4" gate="G$1" pin="SHIELD@5"/>
<wire x1="45.72" y1="177.8" x2="48.26" y2="177.8" width="0.1524" layer="91"/>
<label x="48.26" y="177.8" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="J4" gate="G$1" pin="SHIELD@6"/>
<wire x1="45.72" y1="175.26" x2="48.26" y2="175.26" width="0.1524" layer="91"/>
<label x="48.26" y="175.26" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="R45" gate="G$1" pin="1"/>
<wire x1="35.56" y1="96.52" x2="35.56" y2="99.06" width="0.1524" layer="91"/>
<label x="35.56" y="99.06" size="1.778" layer="95" rot="R90"/>
</segment>
<segment>
<pinref part="C44" gate="G$1" pin="1"/>
<wire x1="60.96" y1="96.52" x2="60.96" y2="99.06" width="0.1524" layer="91"/>
<label x="60.96" y="99.06" size="1.778" layer="95" rot="R90"/>
</segment>
</net>
<net name="USB_DM_F" class="0">
<segment>
<pinref part="L2" gate="G$1" pin="4"/>
<wire x1="208.28" y1="187.96" x2="210.82" y2="187.96" width="0.1524" layer="91"/>
<label x="210.82" y="187.96" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="R40" gate="G$1" pin="1"/>
<wire x1="248.92" y1="193.04" x2="246.38" y2="193.04" width="0.1524" layer="91"/>
<label x="246.38" y="193.04" size="1.778" layer="95" rot="R180"/>
</segment>
</net>
<net name="USB_DP_F" class="0">
<segment>
<pinref part="L2" gate="G$1" pin="3"/>
<wire x1="208.28" y1="182.88" x2="210.82" y2="182.88" width="0.1524" layer="91"/>
<label x="210.82" y="182.88" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="R41" gate="G$1" pin="1"/>
<wire x1="248.92" y1="177.8" x2="246.38" y2="177.8" width="0.1524" layer="91"/>
<label x="246.38" y="177.8" size="1.778" layer="95" rot="R180"/>
</segment>
</net>
<net name="USB_DM" class="0">
<segment>
<pinref part="R40" gate="G$1" pin="2"/>
<wire x1="259.08" y1="193.04" x2="261.62" y2="193.04" width="0.1524" layer="91"/>
<label x="261.62" y="193.04" size="1.778" layer="95" rot="R0"/>
</segment>
</net>
<net name="USB_DP" class="0">
<segment>
<pinref part="R41" gate="G$1" pin="2"/>
<wire x1="259.08" y1="177.8" x2="261.62" y2="177.8" width="0.1524" layer="91"/>
<label x="261.62" y="177.8" size="1.778" layer="95" rot="R0"/>
</segment>
<segment>
<pinref part="R42" gate="G$1" pin="1"/>
<wire x1="314.96" y1="187.96" x2="314.96" y2="190.5" width="0.1524" layer="91"/>
<label x="314.96" y="190.5" size="1.778" layer="95" rot="R90"/>
</segment>
</net>
<net name="USB_DP_PU" class="0">
<segment>
<pinref part="R42" gate="G$1" pin="2"/>
<wire x1="314.96" y1="177.8" x2="314.96" y2="175.26" width="0.1524" layer="91"/>
<label x="314.96" y="175.26" size="1.778" layer="95" rot="R270"/>
</segment>
</net>
<net name="USB_VBUS_DET" class="0">
<segment>
<pinref part="R43" gate="G$1" pin="2"/>
<wire x1="152.4" y1="101.6" x2="152.4" y2="99.06" width="0.1524" layer="91"/>
<label x="152.4" y="99.06" size="1.778" layer="95" rot="R270"/>
</segment>
<segment>
<pinref part="R44" gate="G$1" pin="1"/>
<wire x1="152.4" y1="55.88" x2="152.4" y2="58.42" width="0.1524" layer="91"/>
<label x="152.4" y="58.42" size="1.778" layer="95" rot="R90"/>
</segment>
<segment>
<pinref part="C42" gate="G$1" pin="1"/>
<wire x1="177.8" y1="55.88" x2="177.8" y2="58.42" width="0.1524" layer="91"/>
<label x="177.8" y="58.42" size="1.778" layer="95" rot="R90"/>
</segment>
</net>
</nets></sheet>
</sheets>
</schematic>
</drawing>
</eagle>
