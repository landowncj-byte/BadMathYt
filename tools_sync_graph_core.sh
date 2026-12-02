#!/bin/bash
# Copies the Bad Math "system" docs into graph-core/ so graphify can keep a small, cheap knowledge graph of them.
# usage: bash tools_sync_graph_core.sh
# refresh: graphify skill "/graphify C:/Users/cjlan/repos/BadMathYt/graph-core --update"
#          (or: cd graph-core && graphify extract . --update; add --force if a doc shrank)
# query:   cd graph-core && graphify query "<question>" --budget 3000   (must run from graph-core)
R=/c/Users/cjlan/repos/BadMathYt; G=$R/graph-core; mkdir -p $G
for f in RULES.md AUTOPILOT.md WHATIF-TEMPLATE.md BUILD-BRIEF.md ENGINE-OVERHAUL.md SCHEDULE-NEW.md \
         research/sensbloxx-2026-11-30/BREAKDOWN.md research/sensbloxx-2026-11-30/SCRIPTS.md \
         research/sensbloxx-2026-11-30/DETAILS.md research/trends-2026-12-01/IDEAS.md brand/mascot/TALLY.md research/LESSON-LOG.md research/STORYBOARD-CRAFT.md research/ATTACHMENT-PSYCHOLOGY.md research/ANIMATION-TACTICS.md \
         inbox/town-story-engine/bounce/STORY_PIPELINE.md; do
  [ -f "$R/$f" ] && cp "$R/$f" "$G/$(echo $f | tr '/' '__')"
done
tail -60 $R/BADMATH-MASTER.md > $G/BADMATH-MASTER_tail.md
echo "graph-core synced: $(ls $G/*.md | wc -l) docs"
