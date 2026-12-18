<?php
declare(strict_types=1);
function google_cloud_product_manifest(): array {
 $x=json_decode((string)file_get_contents(__DIR__.'/manifest.json'),true,512,JSON_THROW_ON_ERROR);
 if (($x['provider']??null)!=='GOOGLE_CLOUD' || empty($x['product_id'])) throw new RuntimeException('INVALID_GOOGLE_CLOUD_PRODUCT_MANIFEST');
 return $x;
}
