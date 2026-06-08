#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
FIFA World Cup 2026 - ICS Calendar Generator
Timezone: Asia/Dhaka (UTC+6)
Argentina matches: deepskyblue | Brazil matches: green
Reminder: 15 minutes before each match
"""

events_data = [
    # (uid, dtstart, dtend, summary, location, is_argentina, is_brazil, stage)

    # ──────────────────────── GROUP STAGE ────────────────────────
    # June 12
    ("001","20260612T010000","20260612T030000","⚽ Group A: Mexico vs South Africa","Mexico City",False,False,"Group Stage"),
    ("002","20260612T080000","20260612T100000","⚽ Group A: South Korea vs Czechia","Guadalajara",False,False,"Group Stage"),
    # June 13
    ("003","20260613T010000","20260613T030000","⚽ Group B: Canada vs Bosnia and Herzegovina","Toronto",False,False,"Group Stage"),
    ("004","20260613T070000","20260613T090000","⚽ Group D: USA vs Paraguay","Los Angeles",False,False,"Group Stage"),
    # June 14
    ("005","20260614T010000","20260614T030000","⚽ Group B: Qatar vs Switzerland","San Francisco",False,False,"Group Stage"),
    ("006","20260614T040000","20260614T060000","🇧🇷 Group C: Brazil vs Morocco","New York-New Jersey",False,True,"Group Stage"),
    ("007","20260614T070000","20260614T090000","⚽ Group C: Haiti vs Scotland","Boston",False,False,"Group Stage"),
    ("008","20260614T100000","20260614T120000","⚽ Group D: Australia vs Turkey","Vancouver",False,False,"Group Stage"),
    ("009","20260614T230000","20260615T010000","⚽ Group E: Germany vs Curacao","Houston",False,False,"Group Stage"),
    # June 15
    ("010","20260615T020000","20260615T040000","⚽ Group F: Netherlands vs Japan","Dallas",False,False,"Group Stage"),
    ("011","20260615T050000","20260615T070000","⚽ Group E: Ivory Coast vs Ecuador","Philadelphia",False,False,"Group Stage"),
    ("012","20260615T080000","20260615T100000","⚽ Group F: Sweden vs Tunisia","Monterrey",False,False,"Group Stage"),
    ("013","20260615T220000","20260616T000000","⚽ Group H: Spain vs Cape Verde","Atlanta",False,False,"Group Stage"),
    # June 16
    ("014","20260616T010000","20260616T030000","⚽ Group G: Belgium vs Egypt","Seattle",False,False,"Group Stage"),
    ("015","20260616T040000","20260616T060000","⚽ Group H: Saudi Arabia vs Uruguay","Miami",False,False,"Group Stage"),
    ("016","20260616T070000","20260616T090000","⚽ Group G: Iran vs New Zealand","Los Angeles",False,False,"Group Stage"),
    # June 17
    ("017","20260617T010000","20260617T030000","⚽ Group I: France vs Senegal","New York-New Jersey",False,False,"Group Stage"),
    ("018","20260617T040000","20260617T060000","⚽ Group I: Iraq vs Norway","Boston",False,False,"Group Stage"),
    ("019","20260617T070000","20260617T090000","🇦🇷 Group J: Argentina vs Algeria","Kansas City",True,False,"Group Stage"),
    ("020","20260617T100000","20260617T120000","⚽ Group J: Austria vs Jordan","San Francisco",False,False,"Group Stage"),
    ("021","20260617T230000","20260618T010000","⚽ Group K: Portugal vs DR Congo","Houston",False,False,"Group Stage"),
    # June 18
    ("022","20260618T020000","20260618T040000","⚽ Group L: England vs Croatia","Dallas",False,False,"Group Stage"),
    ("023","20260618T050000","20260618T070000","⚽ Group L: Ghana vs Panama","Toronto",False,False,"Group Stage"),
    ("024","20260618T080000","20260618T100000","⚽ Group K: Uzbekistan vs Colombia","Mexico City",False,False,"Group Stage"),
    ("025","20260618T220000","20260619T000000","⚽ Group A: Czechia vs South Africa","Atlanta",False,False,"Group Stage"),
    # June 19
    ("026","20260619T010000","20260619T030000","⚽ Group B: Switzerland vs Bosnia and Herzegovina","Los Angeles",False,False,"Group Stage"),
    ("027","20260619T040000","20260619T060000","⚽ Group B: Canada vs Qatar","Vancouver",False,False,"Group Stage"),
    ("028","20260619T070000","20260619T090000","⚽ Group A: Mexico vs South Korea","Guadalajara",False,False,"Group Stage"),
    # June 20
    ("029","20260620T010000","20260620T030000","⚽ Group D: USA vs Australia","Seattle",False,False,"Group Stage"),
    ("030","20260620T040000","20260620T060000","⚽ Group C: Scotland vs Morocco","Boston",False,False,"Group Stage"),
    ("031","20260620T070000","20260620T090000","🇧🇷 Group C: Brazil vs Haiti","Philadelphia",False,True,"Group Stage"),
    ("032","20260620T100000","20260620T120000","⚽ Group D: Turkey vs Paraguay","San Francisco",False,False,"Group Stage"),
    ("033","20260620T230000","20260621T010000","⚽ Group F: Netherlands vs Sweden","Houston",False,False,"Group Stage"),
    # June 21
    ("034","20260621T020000","20260621T040000","⚽ Group E: Germany vs Ivory Coast","Toronto",False,False,"Group Stage"),
    ("035","20260621T060000","20260621T080000","⚽ Group E: Ecuador vs Curacao","Kansas City",False,False,"Group Stage"),
    ("036","20260621T100000","20260621T120000","⚽ Group F: Tunisia vs Japan","Monterrey",False,False,"Group Stage"),
    ("037","20260621T220000","20260622T000000","⚽ Group H: Spain vs Saudi Arabia","Atlanta",False,False,"Group Stage"),
    # June 22
    ("038","20260622T010000","20260622T030000","⚽ Group G: Belgium vs Iran","Los Angeles",False,False,"Group Stage"),
    ("039","20260622T040000","20260622T060000","⚽ Group H: Uruguay vs Cape Verde","Miami",False,False,"Group Stage"),
    ("040","20260622T070000","20260622T090000","⚽ Group G: New Zealand vs Egypt","Vancouver",False,False,"Group Stage"),
    ("041","20260622T230000","20260623T010000","🇦🇷 Group J: Argentina vs Austria","Dallas",True,False,"Group Stage"),
    # June 23
    ("042","20260623T030000","20260623T050000","⚽ Group I: France vs Iraq","Philadelphia",False,False,"Group Stage"),
    ("043","20260623T060000","20260623T080000","⚽ Group I: Norway vs Senegal","New York-New Jersey",False,False,"Group Stage"),
    ("044","20260623T090000","20260623T110000","⚽ Group J: Jordan vs Algeria","San Francisco",False,False,"Group Stage"),
    ("045","20260623T230000","20260624T010000","⚽ Group K: Portugal vs Uzbekistan","Houston",False,False,"Group Stage"),
    # June 24
    ("046","20260624T020000","20260624T040000","⚽ Group L: England vs Ghana","Boston",False,False,"Group Stage"),
    ("047","20260624T050000","20260624T070000","⚽ Group L: Panama vs Croatia","Toronto",False,False,"Group Stage"),
    ("048","20260624T080000","20260624T100000","⚽ Group K: Colombia vs DR Congo","Guadalajara",False,False,"Group Stage"),
    # June 25
    ("049","20260625T010000","20260625T030000","⚽ Group B: Switzerland vs Canada","Vancouver",False,False,"Group Stage"),
    ("050","20260625T010000","20260625T030000","⚽ Group B: Bosnia and Herzegovina vs Qatar","Seattle",False,False,"Group Stage"),
    ("051","20260625T040000","20260625T060000","⚽ Group C: Morocco vs Haiti","Atlanta",False,False,"Group Stage"),
    ("052","20260625T040000","20260625T060000","🇧🇷 Group C: Scotland vs Brazil","Miami",False,True,"Group Stage"),
    ("053","20260625T070000","20260625T090000","⚽ Group A: South Africa vs South Korea","Monterrey",False,False,"Group Stage"),
    ("054","20260625T070000","20260625T090000","⚽ Group A: Czechia vs Mexico","Mexico City",False,False,"Group Stage"),
    # June 26
    ("055","20260626T020000","20260626T040000","⚽ Group E: Curacao vs Ivory Coast","Philadelphia",False,False,"Group Stage"),
    ("056","20260626T020000","20260626T040000","⚽ Group E: Ecuador vs Germany","New York-New Jersey",False,False,"Group Stage"),
    ("057","20260626T050000","20260626T070000","⚽ Group F: Tunisia vs Netherlands","Kansas City",False,False,"Group Stage"),
    ("058","20260626T050000","20260626T070000","⚽ Group F: Japan vs Sweden","Dallas",False,False,"Group Stage"),
    ("059","20260626T080000","20260626T100000","⚽ Group D: Turkey vs USA","Los Angeles",False,False,"Group Stage"),
    ("060","20260626T080000","20260626T100000","⚽ Group D: Paraguay vs Australia","San Francisco",False,False,"Group Stage"),
    # June 27
    ("061","20260627T010000","20260627T030000","⚽ Group I: Norway vs France","Boston",False,False,"Group Stage"),
    ("062","20260627T010000","20260627T030000","⚽ Group I: Senegal vs Iraq","Toronto",False,False,"Group Stage"),
    ("063","20260627T060000","20260627T080000","⚽ Group H: Cape Verde vs Saudi Arabia","Houston",False,False,"Group Stage"),
    ("064","20260627T060000","20260627T080000","⚽ Group H: Uruguay vs Spain","Guadalajara",False,False,"Group Stage"),
    ("065","20260627T090000","20260627T110000","⚽ Group G: New Zealand vs Belgium","Vancouver",False,False,"Group Stage"),
    ("066","20260627T090000","20260627T110000","⚽ Group G: Egypt vs Iran","Seattle",False,False,"Group Stage"),
    # June 28
    ("067","20260628T030000","20260628T050000","⚽ Group L: Panama vs England","New York-New Jersey",False,False,"Group Stage"),
    ("068","20260628T030000","20260628T050000","⚽ Group L: Croatia vs Ghana","Philadelphia",False,False,"Group Stage"),
    ("069","20260628T053000","20260628T073000","⚽ Group K: Colombia vs Portugal","Miami",False,False,"Group Stage"),
    ("070","20260628T053000","20260628T073000","⚽ Group K: DR Congo vs Uzbekistan","Atlanta",False,False,"Group Stage"),
    ("071","20260628T080000","20260628T100000","⚽ Group J: Algeria vs Austria","Kansas City",False,False,"Group Stage"),
    ("072","20260628T080000","20260628T100000","🇦🇷 Group J: Jordan vs Argentina","Dallas",True,False,"Group Stage"),

    # ──────────────────────── ROUND OF 32 ────────────────────────
    ("073","20260629T010000","20260629T030000","⚽ Round of 32 - Match 1","Los Angeles",False,False,"Round of 32"),
    ("074","20260629T230000","20260630T010000","⚽ Round of 32 - Match 2","Houston",False,False,"Round of 32"),
    ("075","20260630T023000","20260630T043000","⚽ Round of 32 - Match 3","Boston",False,False,"Round of 32"),
    ("076","20260630T070000","20260630T090000","⚽ Round of 32 - Match 4","Monterrey",False,False,"Round of 32"),
    ("077","20260630T230000","20260701T010000","⚽ Round of 32 - Match 5","Dallas",False,False,"Round of 32"),
    ("078","20260701T030000","20260701T050000","⚽ Round of 32 - Match 6","New York-New Jersey",False,False,"Round of 32"),
    ("079","20260701T070000","20260701T090000","⚽ Round of 32 - Match 7","Mexico City",False,False,"Round of 32"),
    ("080","20260701T220000","20260702T000000","⚽ Round of 32 - Match 8","Atlanta",False,False,"Round of 32"),
    ("081","20260702T020000","20260702T040000","⚽ Round of 32 - Match 9","Seattle",False,False,"Round of 32"),
    ("082","20260702T060000","20260702T080000","⚽ Round of 32 - Match 10","San Francisco",False,False,"Round of 32"),
    ("083","20260703T010000","20260703T030000","⚽ Round of 32 - Match 11","Los Angeles",False,False,"Round of 32"),
    ("084","20260703T050000","20260703T070000","⚽ Round of 32 - Match 12","Toronto",False,False,"Round of 32"),
    ("085","20260703T090000","20260703T110000","⚽ Round of 32 - Match 13","Vancouver",False,False,"Round of 32"),
    ("086","20260704T000000","20260704T020000","⚽ Round of 32 - Match 14","Dallas",False,False,"Round of 32"),
    ("087","20260704T040000","20260704T060000","⚽ Round of 32 - Match 15","Miami",False,False,"Round of 32"),
    ("088","20260704T073000","20260704T093000","⚽ Round of 32 - Match 16","Kansas City",False,False,"Round of 32"),

    # ──────────────────────── ROUND OF 16 ────────────────────────
    ("089","20260704T230000","20260705T010000","⚽ Round of 16 - Match 1","Houston",False,False,"Round of 16"),
    ("090","20260705T030000","20260705T050000","⚽ Round of 16 - Match 2","Philadelphia",False,False,"Round of 16"),
    ("091","20260706T020000","20260706T040000","⚽ Round of 16 - Match 3","New York-New Jersey",False,False,"Round of 16"),
    ("092","20260706T060000","20260706T080000","⚽ Round of 16 - Match 4","Mexico City",False,False,"Round of 16"),
    ("093","20260707T010000","20260707T030000","⚽ Round of 16 - Match 5","Dallas",False,False,"Round of 16"),
    ("094","20260707T060000","20260707T080000","⚽ Round of 16 - Match 6","Seattle",False,False,"Round of 16"),
    ("095","20260707T220000","20260708T000000","⚽ Round of 16 - Match 7","Atlanta",False,False,"Round of 16"),
    ("096","20260708T020000","20260708T040000","⚽ Round of 16 - Match 8","Vancouver",False,False,"Round of 16"),

    # ──────────────────────── QUARTERFINALS ──────────────────────
    ("097","20260710T020000","20260710T040000","⚽ Quarterfinal 1","Boston",False,False,"Quarterfinals"),
    ("098","20260711T010000","20260711T030000","⚽ Quarterfinal 2","Los Angeles",False,False,"Quarterfinals"),
    ("099","20260712T030000","20260712T050000","⚽ Quarterfinal 3","Miami",False,False,"Quarterfinals"),
    ("100","20260712T070000","20260712T090000","⚽ Quarterfinal 4","Kansas City",False,False,"Quarterfinals"),

    # ──────────────────────── SEMIFINALS ─────────────────────────
    ("101","20260715T010000","20260715T030000","⚽ Semifinal 1","Dallas",False,False,"Semifinals"),
    ("102","20260716T010000","20260716T030000","⚽ Semifinal 2","Atlanta",False,False,"Semifinals"),

    # ─────────────────── THIRD PLACE PLAY-OFF ────────────────────
    ("103","20260719T030000","20260719T050000","🥉 Third Place Play-off","Miami",False,False,"Third Place Play-off"),

    # ──────────────────────────── FINAL ──────────────────────────
    ("104","20260720T010000","20260720T030000","🏆 FIFA World Cup 2026 - FINAL","New York-New Jersey",False,False,"Final"),
]

# ─────────────────────────────────────────────────────────────────
# Build ICS content
# ─────────────────────────────────────────────────────────────────
lines = []

lines += [
    "BEGIN:VCALENDAR",
    "VERSION:2.0",
    "PRODID:-//FIFA World Cup 2026//Full Schedule//EN",
    "CALSCALE:GREGORIAN",
    "METHOD:PUBLISH",
    "X-WR-CALNAME:FIFA World Cup 2026",
    "X-WR-TIMEZONE:Asia/Dhaka",
    "X-WR-CALDESC:FIFA World Cup 2026 - Complete Schedule (Dhaka Time / UTC+6)",
    # Timezone definition for Asia/Dhaka (no DST - UTC+6 year-round)
    "BEGIN:VTIMEZONE",
    "TZID:Asia/Dhaka",
    "X-LIC-LOCATION:Asia/Dhaka",
    "BEGIN:STANDARD",
    "TZOFFSETFROM:+0600",
    "TZOFFSETTO:+0600",
    "TZNAME:BST",
    "DTSTART:19700101T000000",
    "END:STANDARD",
    "END:VTIMEZONE",
]

for ev in events_data:
    uid, dtstart, dtend, summary, location, is_arg, is_bra, stage = ev

    # Alarm description — strip flag emojis for readability
    alarm_text = (summary
                  .replace("🇦🇷 ", "")
                  .replace("🇧🇷 ", "")
                  .replace("⚽ ", "")
                  .replace("🥉 ", "")
                  .replace("🏆 ", ""))

    # Description (newlines encoded as \n per RFC 5545)
    desc = f"FIFA World Cup 2026\\n{stage}\\n{alarm_text}\\nVenue: {location}"

    lines += [
        "BEGIN:VEVENT",
        f"UID:wc2026-{uid}@fifawc2026",
        "DTSTAMP:20260608T120000Z",
        f"DTSTART;TZID=Asia/Dhaka:{dtstart}",
        f"DTEND;TZID=Asia/Dhaka:{dtend}",
        f"SUMMARY:{summary}",
        f"LOCATION:{location}",
        f"DESCRIPTION:{desc}",
        f"CATEGORIES:FIFA World Cup 2026,{stage}",
    ]

    # Event color (RFC 7986 COLOR property)
    if is_arg:
        lines.append("COLOR:deepskyblue")   # Sky blue for Argentina
    elif is_bra:
        lines.append("COLOR:green")          # Green for Brazil

    # 15-minute reminder
    lines += [
        "BEGIN:VALARM",
        "TRIGGER:-PT15M",
        "ACTION:DISPLAY",
        f"DESCRIPTION:⚽ Kick-off in 15 min: {alarm_text}",
        "END:VALARM",
        "END:VEVENT",
    ]

lines.append("END:VCALENDAR")

# Write with CRLF line endings (RFC 5545 requirement)
output_path = "/Users/bjit/OfficeProjects/World Cup Schedule/FIFA_World_Cup_2026.ics"
with open(output_path, "w", encoding="utf-8", newline="") as f:
    f.write("\r\n".join(lines) + "\r\n")

# Summary
total        = len(events_data)
arg_matches  = sum(1 for e in events_data if e[5])
bra_matches  = sum(1 for e in events_data if e[6])
group_stage  = sum(1 for e in events_data if e[7] == "Group Stage")
knockouts    = total - group_stage

print(f"✅  ICS file created  →  {output_path}")
print(f"📅  Total events      :  {total}")
print(f"⚽  Group stage       :  {group_stage}")
print(f"🏟️   Knockout matches  :  {knockouts}")
print(f"🇦🇷  Argentina (sky blue): {arg_matches}")
print(f"🇧🇷  Brazil (green)      : {bra_matches}")
