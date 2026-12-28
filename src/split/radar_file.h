/* The radar and Zelda Notes data, for the app without game code: Mochi Builder makes radar.bin from the player's dump
   (scripts/radar_data.py, binary). It stands in for the generated radar_data.h: the same names, read from the file once at the start. */
#pragma once
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

enum { RADAR_NAMES = 137, RADAR_NAME_SIZE = 32, RADAR_MOST = 1 << 16 };
static struct { uint32_t points, levels, places, pictures; } radar_count;
static const struct { uint32_t hash; float x, z; int32_t shrine; } *radar_points;
static const struct { uint32_t hash; float point; } *level_points;
static const uint32_t *place_hash, *picture_hash;
static const char *shrine_names[RADAR_NAMES];
#define RADAR_POINTS ((int)radar_count.points)
#define LEVELS ((int)radar_count.levels)
#define PLACES ((int)radar_count.places)
#define PICTURES ((int)radar_count.pictures)

/* Called before the game starts (src/split/prepare.c). 0 if the file is missing or not whole: then there is no radar. */
int pero_radar_load(const char *path) {
    FILE *f = fopen(path, "rb");
    if (!f) return 0;
    char magic[4];
    char *data = NULL;
    size_t size = 0;
    int fine = fread(magic, 4, 1, f) == 1 && !memcmp(magic, "MWR1", 4) && fread(&radar_count, sizeof radar_count, 1, f) == 1 &&
               radar_count.points < RADAR_MOST && radar_count.levels < RADAR_MOST && radar_count.places < RADAR_MOST && radar_count.pictures < RADAR_MOST;
    const size_t names = RADAR_NAMES * RADAR_NAME_SIZE;
    if (fine) {
        size = names + radar_count.points * sizeof *radar_points + radar_count.levels * sizeof *level_points + (radar_count.places + radar_count.pictures) * 4ul;
        data = malloc(size + 1);
        fine = data && fread(data, 1, size + 1, f) == size;   /* (one more: nothing may follow) */
    }
    fclose(f);
    if (!fine) {
        free(data);
        memset(&radar_count, 0, sizeof radar_count);
        return 0;
    }
    for (int i = 0; i < RADAR_NAMES; i++) {
        data[(i + 1) * RADAR_NAME_SIZE - 1] = 0;
        shrine_names[i] = data + i * RADAR_NAME_SIZE;
    }
    radar_points = (const void *)(data + names);
    level_points = (const void *)(radar_points + radar_count.points);
    place_hash = (const void *)(level_points + radar_count.levels);
    picture_hash = place_hash + radar_count.places;
    for (uint32_t i = 0; i < radar_count.points; i++)
        if (radar_points[i].shrine < -1 || radar_points[i].shrine >= RADAR_NAMES) return memset(&radar_count, 0, sizeof radar_count), 0;
    return 1;
}
