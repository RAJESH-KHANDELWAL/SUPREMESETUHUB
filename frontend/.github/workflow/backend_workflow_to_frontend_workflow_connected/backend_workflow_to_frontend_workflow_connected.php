<?php
/** Structural connectivity check for backend -> frontend workflow directories. */
$directory = __DIR__;
$root = null;
while ($directory !== dirname($directory)) {
    if (is_dir($directory . '/.github/workflow') && is_dir($directory . '/backend/.github/workflow')) {
        $root = $directory;
        break;
    }
    $directory = dirname($directory);
}
if ($root === null) {
    fwrite(STDERR, "FAIL: SUPREMESETUHUB repository root could not be located\n");
    exit(1);
}
$source = $root . '/' . "backend/.github/workflow";
$target = $root . '/' . "frontend/.github/workflow";
if (is_dir($source) && is_dir($target)) {
    echo "PASS: backend workflow directory exists: {$source}\n";
    echo "PASS: frontend workflow directory exists: {$target}\n";
    exit(0);
}
fwrite(STDERR, "FAIL: one or more workflow directories are missing\n");
exit(1);
?>
