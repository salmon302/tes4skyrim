---
id: export-dialogue
title: Export Dialogue
source_url: https://ck.uesp.net/wiki/Export_Dialogue
scraped_at: '2026-12-03T06:31:50Z'
breadcrumbs: []
headings: []
outbound_links:
- target_id: getallowworldinteractions
  text: GetAllowWorldInteractions
- target_id: getfactionrank
  text: GetFactionRank
- target_id: getinfaction
  text: GetInFaction
- target_id: getisaliasref
  text: GetIsAliasRef
- target_id: getisclass
  text: GetIsClass
- target_id: getiscreature
  text: GetIsCreature
- target_id: getiscreaturetype
  text: GetIsCreatureType
- target_id: getisid
  text: GetIsID
- target_id: getisplayablerace
  text: GetIsPlayableRace
- target_id: getisrace
  text: GetIsRace
- target_id: getisreference
  text: GetIsReference
- target_id: getissex
  text: GetIsSex
- target_id: getisvoicetype
  text: GetIsVoiceType
- target_id: ischild
  text: IsChild
- target_id: isinlist
  text: IsInList
---

Export dialogue function exports all the dialogue from every quest in the master file into a tab delimited text file. It includes race, sex, ID (if a line has a getisid=NPC) condition on it, the line of dialogue, the filename, the directory path, and lots of other data.

You can export the dialogue per Quest as well.

The dialogue export evaluates dialogue looking only at these specific condition functions:

- [[getallowworldinteractions|GetAllowWorldInteractions]]
- [[getfactionrank|GetFactionRank]]
- [[getinfaction|GetInFaction]]
- [[getisaliasref|GetIsAliasRef]]
- [[getisclass|GetIsClass]]
- [[getiscreature|GetIsCreature]]
- [[getiscreaturetype|GetIsCreatureType]]
- [GetIsFormType](/wiki/GetIsFormType)
- [[getisid|GetIsID]]
- [[getisplayablerace|GetIsPlayableRace]]
- [[getisrace|GetIsRace]]
- [[getisreference|GetIsReference]]
- [[getissex|GetIsSex]]
- [[getisvoicetype|GetIsVoiceType]]
- [[ischild|IsChild]]
- [[isinlist|IsInList]]

:   :   |  |  |
        | --- | --- |
        | [Protip.jpg](/wiki/File:Protip.jpg) | To view Exported Data, check out the [How to view exported data](/wiki/How_to_view_exported_data) in the [Solutions](/wiki/Category:Solutions) category. |

