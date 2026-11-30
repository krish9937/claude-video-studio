# 4K60 silent render (-w 2) -> mux with the final mix (libx264 crf 14 slow, light unsharp) -> decode check -> Desktop.
$w = "E:\video studio and claude work\work\momo-comic"
$ff = "E:\video studio and claude work\tools\ffmpeg\ffmpeg.exe"; $fp = "E:\video studio and claude work\tools\ffmpeg\ffprobe.exe"
$env:PATH = "E:\video studio and claude work\tools\node;E:\video studio and claude work\tools\ffmpeg;$env:PATH"
Set-Location "$w\film"
npx -y hyperframes@0.8.185 render --resolution landscape-4k --fps 60 -q delivery -w 1 --browser-timeout 900 -o "$w\renders\final_silent_4k.mp4" | Select-Object -Last 3
& $ff -v error -y -i "$w\renders\final_silent_4k.mp4" -i "$w\audio\mix.wav" -map 0:v -map 1:a -vf "unsharp=5:5:0.3" -c:v libx264 -preset slow -crf 14 -profile:v high -pix_fmt yuv420p -r 60 -c:a aac -b:a 256k -shortest -movflags +faststart "$w\renders\final_4k.mp4"
& $fp -v error -count_frames -select_streams v:0 -show_entries stream=width,height,r_frame_rate,nb_read_frames:format=duration -of compact "$w\renders\final_4k.mp4"

