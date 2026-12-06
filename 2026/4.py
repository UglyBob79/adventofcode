#!/usr/bin/env python3

def find_pattern(barcode):
    for l in range(1, len(barcode) + 1):
        pattern = barcode[0:l]

        found = True
        for i in range(len(barcode)):
            if pattern[i % len(pattern)] == '?':
                pattern[i % len(pattern)] = barcode[i]
            
            if barcode[i] != pattern[i % len(pattern)] and barcode[i] != '?':
                found = False
                break
            
        if found:
            return pattern

with open("4.input") as file:
    barcodes = [list(line.strip()) for line in file.readlines()]

    total = 0

    for barcode in barcodes:
        total += len(find_pattern(barcode))

    print(total)

    mega_barcode = [x for barcode in barcodes for x in barcode]            

    print(len(find_pattern(mega_barcode)))