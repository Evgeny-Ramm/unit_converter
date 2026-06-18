#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import argparse

def convert_length(value, from_unit, to_unit):
    # сначала переводим всё в метры
    if from_unit == 'km':
        meters = value * 1000
    elif from_unit == 'cm':
        meters = value / 100
    elif from_unit == 'mm':
        meters = value / 1000
    else:  # 'm'
        meters = value

    # а теперь из метров в нужную единицу
    if to_unit == 'km':
        result = meters / 1000
    elif to_unit == 'cm':
        result = meters * 100
    elif to_unit == 'mm':
        result = meters * 1000
    else:  # 'm'
        result = meters

    return result  # ЭТО ГЛАВНОЕ

def main():
    parser = argparse.ArgumentParser(description="Конвертер длины")
    parser.add_argument("value", type=float, help="Значение")
    parser.add_argument("from_unit", choices=['m', 'km', 'cm', 'mm'], help="Исходная единица")
    parser.add_argument("to_unit", choices=['m', 'km', 'cm', 'mm'], help="Целевая единица")
    args = parser.parse_args()

    result = convert_length(args.value, args.from_unit, args.to_unit)
    print(f"{args.value} {args.from_unit} = {result} {args.to_unit}")

if __name__ == "__main__":
    main()
