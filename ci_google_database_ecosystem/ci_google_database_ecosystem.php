<?php
declare(strict_types=1);

/** Google DATABASE CI: shared Python regression suite plus PHP syntax validation. */
function ciFail(string $message, int $code = 2): void
{
    fwrite(STDERR, "GOOGLE DATABASE CI ERROR: {$message}\\n");
    exit($code);
}

function ciRun(array $command, string $cwd): int
{
    $process = proc_open($command, [0 => STDIN, 1 => STDOUT, 2 => STDERR], $pipes, $cwd);
    if (!is_resource($process)) {
        ciFail('Could not start command: ' . implode(' ', $command));
    }
    return proc_close($process);
}

$repoRoot = null;
for ($candidate = __DIR__; ; $candidate = dirname($candidate)) {
    if (is_file($candidate . '/backend/ci_google_ecosystem/ci_google_ecosystem.py')) {
        $repoRoot = $candidate;
        break;
    }
    $parent = dirname($candidate);
    if ($parent === $candidate) break;
}
if ($repoRoot === null) ciFail('Repository root/shared Google CI runner not found.');

$sharedRunner = $repoRoot . '/backend/ci_google_ecosystem/ci_google_ecosystem.py';
$python = getenv('PYTHON') ?: (PHP_OS_FAMILY === 'Windows' ? 'python' : 'python3');
echo "GOOGLE DATABASE CI: shared Python regression suite\\n";
$pythonExit = ciRun([$python, $sharedRunner, 'database'], $repoRoot);
if ($pythonExit !== 0) ciFail('Shared Python regression suite failed.', $pythonExit);

$scanRoots = ["backend/core/global_ecosystem/global_core_ecosystem/global_database_core_ecosystem","backend/api/global_ecosystem/global_api_ecosystem/global_database_api_ecosystem"]; 
$phpFiles = [];
foreach ($scanRoots as $relativeRoot) {
    $scanRoot = $repoRoot . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, $relativeRoot);
    if (!is_dir($scanRoot)) ciFail('Required ecosystem scan directory is missing: ' . $relativeRoot);
    $iterator = new RecursiveIteratorIterator(new RecursiveDirectoryIterator($scanRoot, FilesystemIterator::SKIP_DOTS));
    foreach ($iterator as $fileInfo) {
        if ($fileInfo->isFile() && strtolower($fileInfo->getExtension()) === 'php') {
            $phpFiles[] = $fileInfo->getPathname();
        }
    }
}
sort($phpFiles, SORT_STRING);
if ($phpFiles === []) {
    echo "PHP IMPLEMENTATION SYNTAX CHECK: N/A (no PHP ecosystem source files found)\\n";
} else {
    echo 'PHP IMPLEMENTATION SYNTAX CHECK: ' . count($phpFiles) . " file(s)\\n";
    foreach ($phpFiles as $file) {
        $exitCode = ciRun([PHP_BINARY, '-l', $file], $repoRoot);
        if ($exitCode !== 0) ciFail('PHP syntax validation failed: ' . $file, $exitCode);
    }
}
echo "GOOGLE DATABASE CI RESULT: PASS (Python regression + available PHP syntax checks)\\n";
exit(0);
