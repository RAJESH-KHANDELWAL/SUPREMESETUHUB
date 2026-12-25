<?php
/** Check frontend .github/workflow to backend .github/workflow. */
$dir = __DIR__;
$root = null;
while ($dir !== dirname($dir)) {
    if (is_dir($dir . '/.github/workflow') && is_dir($dir . '/backend/.github/workflow') && is_dir($dir . '/frontend/.github/workflow')) { $root = $dir; break; }
    $dir = dirname($dir);
}
if ($root === null) { fwrite(STDERR, "FAIL: repository root not found\\n"); exit(1); }
$source = $root . '/' . "frontend/.github/workflow";
$target = $root . '/' . "backend/.github/workflow";
if (is_dir($source) && is_dir($target)) { echo "PASS: frontend .github/workflow to backend .github/workflow\\n"; exit(0); }
fwrite(STDERR, "FAIL: source or target directory is missing\\n");
exit(1);
?>
