"""The app's hookshot_test_env.txt. The kit's runtime only looks for its own Ocarina of Time dump, and longshot_env.txt rejects values that
contain a path. hookshot_test_env.txt accepts anything, but it REPLACES longshot_env.txt: all of its lines are copied."""
import os

# The kit compiles game code with -O1. We use -O2 to cut CPU time per frame (aiming for 60 fps). To go back: PERO_GAME_OPT=-O1.
GAME_OPT = {"-O1": os.environ.get("PERO_GAME_OPT", "-O2")}


def settings(profile, folder, dump=None):
    """profile: the text of longshot_env.txt; folder: ours on the PS5; dump: where the .nup is, for an app that does not look for it itself"""
    for old, new in (("RX_VK_TEX_MAX_DIM=512", "RX_VK_TEX_MAX_DIM=1024"), ("RX_VK_TEX_SKIP_MB=2", "RX_VK_TEX_SKIP_MB=16")):
        profile = profile.replace(old, new)   # the kit profile still has the old limit: BotW textures look blocky at 512
    lines = ["HOS_PS5_NUP=%s" % dump] if dump else []
    lines += [
        "RX_VK_GPU_UNSWIZZLE=0",   # the kit's GPU shader uses the Switch 2 layout: use the CPU (src/runtime/tiling_hle.c)
        "HOS_MODS=%s/mods" % folder,   # merged size table (scripts/merge_rstb.py)
        # Follow the present interval the game asks for (2 = 30 fps). The kit forces 1 (for OoT, which keeps time by the clock),
        # and BotW then runs too fast whenever frames come out quicker than requested.
        "HOS_GAME_INTERVAL=1",
        # 1440p (2K) output: forced here because longshot_options.ini on the PS5 still says 1920x1080.
        "HOS_OUTPUT_RES=2560x1440", "HOS_PS5_DISPLAY=2560x1440",
        # the kit rejects a submit when 16 frames are waiting; BotW's movie library drops rejected frames (the video skips)
        "HOS_VIDEO_INPUT_LIMIT=0",
        # BotW's video is drawn and then goes through the upscaler chain (10 programs); the kit drops that chain on AMD GPUs -> black screen
        "RX_VK_NETWORK_KEEP=all",
        # Load each program when the game makes it. After a first session with an empty shader cache the kit switches to loading all
        # of them before the title: 75 s at every start, and one pipeline that never finished (button icons were missing after it).
        "RX_VK_LOAD=create",
        # Record big command buffers on 4 threads. Busy fields went from 28 to 36 fps (render thread submits 22 -> 11 ms a frame).
        # Replaces RX_VK_RECORDER=thread: the kit allows only one of the two. If graphics break, remove this line.
        "RX_VK_PARALLEL=4",
        # Performance (measured with the kit's sampler): a separate render thread, so drawing is not translated while holding the
        # game's display lock, and frame generation is off (the render thread waited inside it, with no visible benefit).
        "RX_VK_ASYNC=1", "RX_VK_FRAMEGEN=0"]
    return profile + "".join(line + "\n" for line in lines)
