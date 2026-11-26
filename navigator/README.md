# ReaLiTea Research Literacy Navigator

Static, device-local prototype based on The ReaLiTea Project (2026), ReaLiTea Framework for the Research Literacy of Language Teachers supplied by the user. Project page: https://www.realitea.info/frae.

Content: five facets, 20 competence areas, 64 competences, 256 level descriptors. Four levels: Initial, Emerging, Advancing, Established. Descriptor wording and context questions were extracted from the supplied Markdown; source wording is retained. Planning prompts are adaptations. Regenerate content with `python import-framework.py source-framework-2026.md`.

The five-axis SVG spider diagram plots each facet's mean of valid 1–4 ratings. Not completed, unanswered and not relevant responses contribute neither to the numerator nor denominator. An entirely unrated facet is null, not zero; the diagram leaves a gap. The profile displays contributing item counts. No overall score is calculated; facet means are descriptive, not validated measurements.

Device-local v1 responses are migrated once into a separate v2 storage key: Emerging/Advancing/Established keep their names; old Not yet and Unsure become Not completed. The original v1 storage remains untouched. Evidence, priorities and plans are preserved, with a notice to review against the updated descriptors. Both backup versions can be restored; exports use v2.

The framework identifies its licence as CC BY-SA 4.0. Framework-derived content and this adaptation are provided under the same licence, with attribution to The ReaLiTea Project. https://creativecommons.org/licenses/by-sa/4.0/

Serve dist as static assets. No dependencies or compilation required. Run node check.cjs for basic non-browser checks. All user responses are kept in browser localStorage; JSON export/import provides backups. Print the profile or development plan through the browser to save as PDF. No responses are sent to a server. Browser visual QA and optional WebMCP runtime validation have not been performed.
Brand assets: ReaLiTea logo supplied by the user, used unchanged. European flag SVG sourced from https://commons.wikimedia.org/wiki/File:Flag_of_Europe.svg (original file https://upload.wikimedia.org/wikipedia/commons/b/b7/Flag_of_Europe.svg). Footer funding disclaimer supplied by the user. Both images are served locally.
