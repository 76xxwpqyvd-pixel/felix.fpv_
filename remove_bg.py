<!DOCTYPE html PUBLIC "-//W3C//DTD HTML 4.01//EN" "http://www.w3.org/TR/html4/strict.dtd">
<html>
<head>
  <meta http-equiv="Content-Type" content="text/html; charset=utf-8">
  <meta http-equiv="Content-Style-Type" content="text/css">
  <title></title>
  <meta name="Generator" content="Cocoa HTML Writer">
  <meta name="CocoaVersion" content="2575.5">
  <style type="text/css">
    p.p1 {margin: 0.0px 0.0px 0.0px 0.0px; font: 12.0px Times; color: #c1c1c1; -webkit-text-stroke: #c1c1c1; background-color: #8aae44; background-color: rgba(138, 174, 68, 0.2)}
    p.p2 {margin: 0.0px 0.0px 0.0px 0.0px; font: 12.0px Times; color: #b76fb3; -webkit-text-stroke: #b76fb3; background-color: #8aae44; background-color: rgba(138, 174, 68, 0.2)}
    p.p3 {margin: 0.0px 0.0px 0.0px 0.0px; font: 12.0px Times; color: #8cd3fe; -webkit-text-stroke: #8cd3fe; background-color: #8aae44; background-color: rgba(138, 174, 68, 0.2)}
    p.p4 {margin: 0.0px 0.0px 0.0px 0.0px; font: 12.0px Times; color: #598a43; -webkit-text-stroke: #598a43; background-color: #8aae44; background-color: rgba(138, 174, 68, 0.2)}
    p.p5 {margin: 0.0px 0.0px 0.0px 0.0px; font: 12.0px Times; color: #43c0a0; -webkit-text-stroke: #43c0a0; background-color: #8aae44; background-color: rgba(138, 174, 68, 0.2)}
    p.p6 {margin: 0.0px 0.0px 0.0px 0.0px; font: 12.0px Times; color: #c27e65; -webkit-text-stroke: #c27e65; background-color: #8aae44; background-color: rgba(138, 174, 68, 0.2)}
    p.p7 {margin: 0.0px 0.0px 0.0px 0.0px; font: 12.0px Times; -webkit-text-stroke: #000000; min-height: 14.0px}
    span.s1 {font-kerning: none; color: #b76fb3; -webkit-text-stroke: 0px #b76fb3}
    span.s2 {font-kerning: none}
    span.s3 {font-kerning: none; color: #c1c1c1; -webkit-text-stroke: 0px #c1c1c1}
    span.s4 {font-kerning: none; color: #4689cc; -webkit-text-stroke: 0px #4689cc}
    span.s5 {font-kerning: none; color: #d4d69a; -webkit-text-stroke: 0px #d4d69a}
    span.s6 {font-kerning: none; color: #cacaca; -webkit-text-stroke: 0px #cacaca}
    span.s7 {font-kerning: none; color: #a7c598; -webkit-text-stroke: 0px #a7c598}
    span.s8 {font-kerning: none; color: #c27e65; -webkit-text-stroke: 0px #c27e65}
  </style>
</head>
<body>
<p class="p1"><span class="s1">rom</span><span class="s2"> PIL </span><span class="s1">import</span><span class="s2"> Image</span></p>
<p class="p2"><span class="s2">import</span><span class="s3"> os</span></p>
<p class="p3"><span class="s4">def</span><span class="s3"> </span><span class="s5">remove_black_background</span><span class="s3">(</span><span class="s2">image_path</span><span class="s3">, </span><span class="s2">output_path</span><span class="s3">, </span><span class="s2">threshold</span><span class="s6">=</span><span class="s7">15</span><span class="s3">):</span></p>
<p class="p1"><span class="s2"><span class="Apple-converted-space">    </span></span><span class="s1">try</span><span class="s2">:</span></p>
<p class="p1"><span class="s2"><span class="Apple-converted-space">        </span>img </span><span class="s6">=</span><span class="s2"> Image.open(image_path).convert(</span><span class="s8">"RGBA"</span><span class="s2">)</span></p>
<p class="p1"><span class="s2"><span class="Apple-converted-space">        </span>datas </span><span class="s6">=</span><span class="s2"> img.getdata()</span></p>
<p class="p1"><span class="s2"><span class="Apple-converted-space">        </span>new_data </span><span class="s6">=</span><span class="s2"> []</span></p>
<p class="p1"><span class="s2"><span class="Apple-converted-space">        </span></span><span class="s1">for</span><span class="s2"> item </span><span class="s1">in</span><span class="s2"> datas:</span></p>
<p class="p4"><span class="s3"><span class="Apple-converted-space">            </span></span><span class="s2"># Check if pixel is close to black (r, g, b &lt; threshold)</span></p>
<p class="p1"><span class="s2"><span class="Apple-converted-space">            </span></span><span class="s1">if</span><span class="s2"> item[</span><span class="s7">0</span><span class="s2">] </span><span class="s6">&lt;</span><span class="s2"> threshold </span><span class="s4">and</span><span class="s2"> item[</span><span class="s7">1</span><span class="s2">] </span><span class="s6">&lt;</span><span class="s2"> threshold </span><span class="s4">and</span><span class="s2"> item[</span><span class="s7">2</span><span class="s2">] </span><span class="s6">&lt;</span><span class="s2"> threshold:</span></p>
<p class="p4"><span class="s3"><span class="Apple-converted-space">                </span></span><span class="s2"># Make it transparent</span></p>
<p class="p1"><span class="s2"><span class="Apple-converted-space">                </span>new_data.append((</span><span class="s7">255</span><span class="s2">, </span><span class="s7">255</span><span class="s2">, </span><span class="s7">255</span><span class="s2">, </span><span class="s7">0</span><span class="s2">))</span></p>
<p class="p1"><span class="s2"><span class="Apple-converted-space">            </span></span><span class="s1">else</span><span class="s2">:</span></p>
<p class="p1"><span class="s2"><span class="Apple-converted-space">                </span>new_data.append(item)</span></p>
<p class="p1"><span class="s2"><span class="Apple-converted-space">        </span>img.putdata(new_data)</span></p>
<p class="p1"><span class="s2"><span class="Apple-converted-space">        </span>img.save(output_path, </span><span class="s8">"PNG"</span><span class="s2">)</span></p>
<p class="p1"><span class="s2"><span class="Apple-converted-space">        </span></span><span class="s5">print</span><span class="s2">(</span><span class="s4">f</span><span class="s8">"Processed: </span><span class="s4">{</span><span class="s2">image_path</span><span class="s4">}</span><span class="s8"> -&gt; </span><span class="s4">{</span><span class="s2">output_path</span><span class="s4">}</span><span class="s8">"</span><span class="s2">)</span></p>
<p class="p5"><span class="s3"><span class="Apple-converted-space">    </span></span><span class="s1">except</span><span class="s3"> </span><span class="s2">Exception</span><span class="s3"> </span><span class="s1">as</span><span class="s3"> e:</span></p>
<p class="p6"><span class="s3"><span class="Apple-converted-space">        </span></span><span class="s5">print</span><span class="s3">(</span><span class="s4">f</span><span class="s2">"Error processing </span><span class="s4">{</span><span class="s3">image_path</span><span class="s4">}</span><span class="s2">: </span><span class="s4">{</span><span class="s3">e</span><span class="s4">}</span><span class="s2">"</span><span class="s3">)</span></p>
<p class="p4"><span class="s2"># Process specific files</span></p>
<p class="p1"><span class="s2">files_to_process </span><span class="s6">=</span><span class="s2"> [</span></p>
<p class="p6"><span class="s3"><span class="Apple-converted-space">    </span>(</span><span class="s2">"assets/generated/gopro.png"</span><span class="s3">, </span><span class="s2">"assets/generated/gopro_clean.png"</span><span class="s3">),</span></p>
<p class="p6"><span class="s3"><span class="Apple-converted-space">    </span>(</span><span class="s2">"assets/generated/mini5.png"</span><span class="s3">, </span><span class="s2">"assets/generated/mini5_clean.png"</span><span class="s3">),</span></p>
<p class="p6"><span class="s3"><span class="Apple-converted-space">    </span>(</span><span class="s2">"assets/generated/sony_zve10.png"</span><span class="s3">, </span><span class="s2">"assets/generated/sony_zve10_clean.png"</span><span class="s3">),</span></p>
<p class="p6"><span class="s3"><span class="Apple-converted-space">    </span>(</span><span class="s2">"assets/uploads/IMG_5329 2.PNG"</span><span class="s3">, </span><span class="s2">"assets/uploads/drone_clean.png"</span><span class="s3">)</span></p>
<p class="p1"><span class="s2">]</span></p>
<p class="p1"><span class="s1">for</span><span class="s2"> input_file, output_file </span><span class="s1">in</span><span class="s2"> files_to_process:</span></p>
<p class="p1"><span class="s2"><span class="Apple-converted-space">    </span></span><span class="s1">if</span><span class="s2"> os.path.exists(input_file):</span></p>
<p class="p1"><span class="s2"><span class="Apple-converted-space">        </span>remove_black_background(input_file, output_file)</span></p>
<p class="p1"><span class="s2"><span class="Apple-converted-space">    </span></span><span class="s1">else</span><span class="s2">:</span></p>
<p class="p1"><span class="s2"><span class="Apple-converted-space">        </span></span><span class="s5">print</span><span class="s2">(</span><span class="s4">f</span><span class="s8">"File not found: </span><span class="s4">{</span><span class="s2">input_file</span><span class="s4">}</span><span class="s8">"</span><span class="s2">)</span></p>
<p class="p7"><span class="s2"></span><br></p>
</body>
</html>
