# Bloc HEVC x86 de Windows : ajoute la prédiction intra nouvelle de Chromium 158 (comme Linux x64)
g = ".workspace/src/third_party/ffmpeg/ffmpeg_generated.gni"
s = open(g, encoding="utf-8", newline="").read()
a = s.index("# The x86 half"); b = s.index("# The arm64 half")
bloc = s[a:b]
for avant, ajout in [('    "libavcodec/x86/hevc/dsp_init.c",\n', '    "libavcodec/x86/hevc/pred_init.c",\n'),
                     ('    "libavcodec/x86/hevc/mc.asm",\n', '    "libavcodec/x86/hevc/autorename_libavcodec_x86_hevc_pred.asm",\n'),
                     ('  ffmpeg_asm_include_dirs += [\n', None)]:
    assert bloc.count(avant) == 1, avant
    if ajout:
        bloc = bloc.replace(avant, avant + ajout)
    else:
        bloc = bloc.replace(avant, '  ffmpeg_asm_deps += [\n    "libavcodec/x86/hevc/pred.asm",\n  ]\n' + avant)
open(g, "w", encoding="utf-8", newline="").write(s[:a] + bloc + s[b:])
print("bloc HEVC Windows complété")
