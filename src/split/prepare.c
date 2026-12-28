/* Before the game starts: the two files that Mochi Builder made from the player's dump (scripts/mochi/game.py).
   - The merged size table becomes a mod, as in the build on a computer. Without it the game runs out of memory while it loads.
   - radar.bin is read for the radar and the notes. */
#include "game_loader.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>

#define TABLE "System/Resource/ResourceSizeTable.product.srsizetable"
int pero_radar_load(const char *path);   /* radar_file.h */
int game_prepare(const char *files);

static char *read_whole(const char *path, size_t *size) {
    FILE *f = fopen(path, "rb");
    if (!f) return NULL;
    enum { MOST = 8 << 20 };
    char *data = malloc(MOST);
    *size = data ? fread(data, 1, MOST, f) : 0;
    fclose(f);
    if (*size) return data;
    free(data);
    return NULL;
}
static int make_folders(const char *path) { /* those on the way to a file */
    char part[400];
    for (const char *p = path + 1; (p = strchr(p, '/')); p++) {
        snprintf(part, sizeof part, "%.*s", (int)(p - path), path);
        mkdir(part, 0777);
    }
    return 1;
}

int game_prepare(const char *files) {
    static const char target[] = DATA_DIR "/mods/wild2recomp-rstb/romfs/" TABLE;
    char path[400], part[sizeof target + 8];
    size_t size = 0, old = 0;
    snprintf(path, sizeof path, "%s/size-table.bin", files);
    char *table = read_whole(path, &size), *now = read_whole(target, &old);
    int fine = !!table;
    if (table && (!now || old != size || memcmp(table, now, size))) {
        make_folders(target);
        snprintf(part, sizeof part, "%s.part", target);
        FILE *f = fopen(part, "wb");
        fine = f && fwrite(table, 1, size, f) == size;
        if (f && fclose(f)) fine = 0;
        fine = fine && !rename(part, target);
        game_log("the size table is %s", fine ? "in the mods folder" : "NOT written");
    }
    free(table), free(now);
    snprintf(path, sizeof path, "%s/radar.bin", files);
    const int radar = pero_radar_load(path);
    game_log("size table %d, radar %d", fine, radar);
    return fine && radar;
}
