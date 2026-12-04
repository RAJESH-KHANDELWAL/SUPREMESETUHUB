<?php
declare(strict_types=1);
function google_cloud_catalog_products(): array {
 $root=__DIR__.'/products'; $rows=[]; if(!is_dir($root)) return $rows;
 $it=new RecursiveIteratorIterator(new RecursiveDirectoryIterator($root,FilesystemIterator::SKIP_DOTS));
 foreach($it as $f){if($f->getFilename()==='manifest.json'){$x=json_decode((string)file_get_contents($f->getPathname()),true,512,JSON_THROW_ON_ERROR);if(($x['provider']??null)==='GOOGLE_CLOUD')$rows[]=$x;}}
 usort($rows,fn($a,$b)=>strcmp($a['product_name'],$b['product_name'])); return $rows;
}
