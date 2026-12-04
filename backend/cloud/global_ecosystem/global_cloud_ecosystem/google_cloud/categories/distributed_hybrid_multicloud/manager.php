<?php
declare(strict_types=1);
/** Read-only category catalogue facade. */
final class GoogleCloudDistributedHybridMulticloudCategoryManager
{
    public static function catalog(): array
    {
        return json_decode((string) file_get_contents(__DIR__ . DIRECTORY_SEPARATOR . 'catalog.json'), true, 512, JSON_THROW_ON_ERROR);
    }
    public static function status(): array
    {
        $data = self::catalog();
        return ['provider'=>'Google Cloud','layer'=>'CLOUD','category_id'=>$data['category_id'],'category_name'=>$data['category_name'],'product_count'=>$data['product_count'],'live_connection_verified'=>false];
    }
}
