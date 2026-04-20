#!/usr/bin/env python3
"""
Bridge hand record parser for Yotsuya club PDF format.
Parses hand records into CSV and JSON.

Usage:
    python3 parse_bridge_hands.py

Input:  hands_raw.py (the BOARDS dict defined below)
Output: bridge_hands.csv, bridge_hands.json
"""

import csv
import json

# ── Hand data extracted from PDF ─────────────────────────────────────────────
# Format: board_number: {seat: (spades, hearts, diamonds, clubs)}
# Void suits represented as empty string ""

BOARDS = {
    1: {
        "N": ("J54",    "A10842", "K95",    "43"),
        "E": ("76",     "95",     "A632",   "AQ876"),
        "S": ("KQ82",   "J763",   "Q108",   "K10"),
        "W": ("A1093",  "KQ",     "J74",    "J952"),
    },
    2: {
        "N": ("J876",   "KQ42",   "K4",     "K74"),
        "E": ("KQ104",  "876",    "A5",     "J1062"),
        "S": ("932",    "A953",   "QJ86",   "85"),
        "W": ("A5",     "J10",    "109732", "AQ93"),
    },
    3: {
        "N": ("KJ",     "AQJ1032","42",     "AK4"),
        "E": ("A643",   "K864",   "",       "QJ732"),
        "S": ("Q52",    "97",     "AQJ96",  "1085"),
        "W": ("10987",  "5",      "K108753","96"),
    },
    4: {
        "N": ("J86",    "A743",   "K102",   "K42"),
        "E": ("A1094",  "8",      "87",     "AQJ1098"),
        "S": ("K2",     "KQ106",  "A6543",  "65"),
        "W": ("Q753",   "J952",   "QJ9",    "73"),
    },
    5: {
        "N": ("KQ854",  "43",     "86",     "QJ104"),
        "E": ("A",      "AQ7",    "AKJ52",  "9865"),
        "S": ("10",     "K98652", "Q974",   "A2"),
        "W": ("J97632", "J10",    "103",    "K73"),
    },
    6: {
        "N": ("Q108",   "A84",    "A10632", "K10"),
        "E": ("954",    "K3",     "K74",    "Q7632"),
        "S": ("J762",   "765",    "QJ5",    "954"),
        "W": ("AK3",    "QJ1092", "98",     "AJ8"),
    },
    7: {
        "N": ("Q1094",  "7",      "Q754",   "J853"),
        "E": ("A862",   "A843",   "A8",     "K102"),
        "S": ("K53",    "KQ1095", "J2",     "964"),
        "W": ("J7",     "J62",    "K10963", "AQ7"),
    },
    8: {
        "N": ("10843",  "J8",     "8653",   "A64"),
        "E": ("Q97",    "A9763",  "AJ109",  "2"),
        "S": ("AKJ6",   "54",     "72",     "KQ953"),
        "W": ("52",     "KQ102",  "KQ4",    "J1087"),
    },
    9: {
        "N": ("J86",    "QJ",     "A105432","106"),
        "E": ("Q102",   "32",     "QJ7",    "Q8542"),
        "S": ("AK5",    "A865",   "K98",    "AJ7"),
        "W": ("9743",   "K10974", "6",      "K93"),
    },
    10: {
        "N": ("63",     "K109864","Q87",    "A2"),
        "E": ("Q92",    "J7",     "K9432",  "J105"),
        "S": ("874",    "",       "AJ105",  "Q98764"),
        "W": ("AKJ105", "AQ532",  "6",      "K3"),
    },
    11: {
        "N": ("842",    "643",    "QJ864",  "A8"),
        "E": ("A7",     "K1052",  "95",     "KQ1032"),
        "S": ("J1095",  "J97",    "K102",   "954"),
        "W": ("KQ63",   "AQ8",    "A73",    "J76"),
    },
    12: {
        "N": ("QJ9652", "J",      "A75",    "872"),
        "E": ("7",      "1098752","108",    "Q963"),
        "S": ("AK83",   "A4",     "QJ62",   "AJ10"),
        "W": ("104",    "KQ63",   "K943",   "K54"),
    },
    13: {
        "N": ("J762",   "Q84",    "J85",    "Q72"),
        "E": ("K9",     "A973",   "96",     "KJ643"),
        "S": ("A108",   "1065",   "KQ102",  "A85"),
        "W": ("Q543",   "KJ2",    "A743",   "109"),
    },
    14: {
        "N": ("KJ752",  "K",      "53",     "KJ1062"),
        "E": ("A109864","AQ9",    "A1062",  ""),
        "S": ("Q",      "10852",  "KQJ84",  "AQ8"),
        "W": ("3",      "J7643",  "97",     "97543"),
    },
    15: {
        "N": ("K854",   "",       "K1065",  "109642"),
        "E": ("AJ7",    "AK62",   "Q",      "AQ753"),
        "S": ("Q93",    "QJ93",   "9842",   "J8"),
        "W": ("1062",   "108754", "AJ73",   "K"),
    },
    16: {
        "N": ("AQ106",  "K75",    "742",    "Q98"),
        "E": ("73",     "832",    "Q109865","J6"),
        "S": ("KJ85",   "A94",    "A3",     "AK105"),
        "W": ("942",    "QJ106",  "KJ",     "7432"),
    },
    17: {
        "N": ("87542",  "52",     "J543",   "96"),
        "E": ("KJ6",    "J10",    "A1096",  "Q1032"),
        "S": ("A109",   "A986",   "K82",    "KJ8"),
        "W": ("Q3",     "KQ743",  "Q7",     "A754"),
    },
    18: {
        "N": ("109864", "2",      "KQ8",    "10954"),
        "E": ("AQJ3",   "A7",     "643",    "AJ32"),
        "S": ("72",     "K10983", "A1095",  "Q7"),
        "W": ("K5",     "QJ654",  "J72",    "K86"),
    },
    19: {
        "N": ("102",    "1086",   "K107",   "A10642"),
        "E": ("KQ863",  "A43",    "J52",    "85"),
        "S": ("J5",     "Q9",     "AQ86",   "KQJ97"),
        "W": ("A974",   "KJ752",  "943",    "3"),
    },
    20: {
        "N": ("QJ43",   "QJ754",  "8",      "Q53"),
        "E": ("K865",   "K62",    "752",    "1072"),
        "S": ("A10",    "A3",     "AKQ10964","J4"),
        "W": ("972",    "1098",   "J3",     "AK986"),
    },
    21: {
        "N": ("A5",     "10964",  "J10542", "A3"),
        "E": ("J94",    "KJ5",    "K63",    "8764"),
        "S": ("Q732",   "2",      "AQ98",   "KQJ2"),
        "W": ("K1086",  "AQ873",  "7",      "1095"),
    },
    22: {
        "N": ("AKJ52",  "Q96",    "A",      "KJ62"),
        "E": ("964",    "104",    "K10873", "Q87"),
        "S": ("83",     "KJ852",  "J652",   "103"),
        "W": ("Q107",   "A73",    "Q94",    "A954"),
    },
    23: {
        "N": ("73",     "KQ",     "A7",     "AQJ9832"),
        "E": ("AK54",   "32",     "J8532",  "106"),
        "S": ("Q86",    "J9754",  "Q94",    "K7"),
        "W": ("J1092",  "A1086",  "K106",   "54"),
    },
    24: {
        "N": ("K",      "KQ97",   "A10974", "AJ5"),
        "E": ("1086532","6",      "J632",   "64"),
        "S": ("AQJ97",  "J1042",  "",       "10932"),
        "W": ("4",      "A853",   "KQ85",   "KQ87"),
    },
}


def count_hcp(hand):
    """Count high card points for one suit or full hand."""
    hcp_map = {"A": 4, "K": 3, "Q": 2, "J": 1}
    total = 0
    for suit in hand:
        for card in suit:
            total += hcp_map.get(card, 0)
    return total


def hand_to_dict(board_num, seat, cards):
    spades, hearts, diamonds, clubs = cards
    hcp = count_hcp(cards)
    return {
        "board": board_num,
        "seat": seat,
        "spades": spades,
        "hearts": hearts,
        "diamonds": diamonds,
        "clubs": clubs,
        "hcp": hcp,
    }


def write_csv(records, path="bridge_hands.csv"):
    fieldnames = ["board", "seat", "spades", "hearts", "diamonds", "clubs", "hcp"]
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(records)
    print(f"CSV written: {path} ({len(records)} rows)")


def write_json(boards_dict, records, path="bridge_hands.json"):
    # Build a board-centric structure for easy app consumption
    output = {
        "session": "2026-04-20 Yotsuya Monday Afternoon Open",
        "boards": []
    }
    for board_num in sorted(boards_dict.keys()):
        board_records = [r for r in records if r["board"] == board_num]
        board_entry = {
            "board": board_num,
            "dealer": ["N","E","S","W"][(board_num - 1) % 4],
            "vulnerability": _vulnerability(board_num),
            "hands": {r["seat"]: r for r in board_records}
        }
        output["boards"].append(board_entry)

    with open(path, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)
    print(f"JSON written: {path} ({len(boards_dict)} boards)")


def _vulnerability(board_num):
    """Standard bridge vulnerability cycle."""
    vul_cycle = {
        1: "None", 2: "NS",  3: "EW",  4: "Both",
        5: "NS",   6: "EW",  7: "Both",8: "None",
        9: "EW",  10: "Both",11: "None",12: "NS",
        13: "Both",14: "None",15: "NS", 16: "EW",
    }
    return vul_cycle[((board_num - 1) % 16) + 1]


def main():
    records = []
    for board_num, seats in sorted(BOARDS.items()):
        for seat, cards in seats.items():
            records.append(hand_to_dict(board_num, seat, cards))

    write_csv(records)
    write_json(BOARDS, records)

    # Quick sanity check
    print("\nSample output (Board 1):")
    for r in [r for r in records if r["board"] == 1]:
        print(f"  {r['seat']}: ♠{r['spades']} ♥{r['hearts']} ♦{r['diamonds']} ♣{r['clubs']}  HCP={r['hcp']}")


if __name__ == "__main__":
    main()
