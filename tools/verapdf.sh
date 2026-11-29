#!/bin/sh
# PDF/A-1a, CHECKED BY veraPDF, the reference validator: « make -f build.mk
# validate ». veraPDF is Java; it is fetched once, with its dependencies, by
# Maven from Maven Central into .verapdf/ (which git ignores), and run in
# the flavour of the part tools/pdfa.py declares (PART), level A: 1a since
# 29 November 2026, 2a before. It prints PASS or FAIL and exits non-zero on
# FAIL, a missing Java or a missing Maven -- it never reports a check it
# could not run.
set -e
VERSION=1.28.2
DIR="$(dirname "$0")/../.verapdf"
PDF="${1:-gramatiko.pdf}"
command -v java >/dev/null || { echo "verapdf: no java -- PDF/A NOT CHECKED"; exit 2; }
if [ ! -f "$DIR/lib/greenfield-apps-$VERSION.jar" ]; then
  command -v mvn >/dev/null || { echo "verapdf: no maven to fetch veraPDF -- PDF/A NOT CHECKED"; exit 2; }
  mkdir -p "$DIR"
  cat > "$DIR/pom.xml" <<POM
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>local</groupId><artifactId>verapdf</artifactId><version>1</version>
  <dependencies><dependency><groupId>org.verapdf.apps</groupId>
    <artifactId>greenfield-apps</artifactId><version>$VERSION</version></dependency></dependencies>
</project>
POM
  (cd "$DIR" && mvn -q -B dependency:copy-dependencies -DoutputDirectory=lib)
fi
# the part the volume declares, tools/pdfa.py's PART; level A, the volume being tagged
PART=$(sed -n "s/^PART = '\([0-9]\)'.*/\1/p" "$(dirname "$0")/pdfa.py")
[ -n "$PART" ] || { echo "verapdf: no PART in tools/pdfa.py -- PDF/A NOT CHECKED"; exit 2; }
OUT=$(java -cp "$DIR/lib/*" org.verapdf.apps.GreenfieldCliWrapper --flavour "${PART}a" --format text "$PDF" 2>/dev/null)
echo "$OUT"
case "$OUT" in PASS*) exit 0 ;; *) exit 1 ;; esac
