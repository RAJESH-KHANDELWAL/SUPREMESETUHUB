<?php
/** Repository architecture CI entry point. */
require_once dirname(__DIR__, 4).'/foundation/manager.php';
require_once dirname(__DIR__, 4).'/infrastructure/manager.php';
$reports = [(new RepositoryFoundationManager())->health(), (new RepositoryInfrastructureManager())->health()];
$healthy = $reports[0]['healthy'] && $reports[1]['healthy'];
echo json_encode(['name'=>'REPOSITORY ARCHITECTURE CI','status'=>$healthy?'PASS':'FAIL','reports'=>$reports,'healthy'=>$healthy], JSON_PRETTY_PRINT).PHP_EOL;
exit($healthy ? 0 : 1);
