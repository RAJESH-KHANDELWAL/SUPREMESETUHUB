<?php
declare(strict_types=1);
/** Metadata-only facade for Git Large File Storage. */
final class GitHubGitLfsProductManager
{
    public const PRODUCT_SLUG = 'git_lfs';
    public const PRODUCT_NAME = 'Git Large File Storage';
    public const DOCS_URL = 'https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-git-large-file-storage';
    public static function metadata(): array
    {
        return ['provider'=>'github','slug'=>self::PRODUCT_SLUG,'name'=>self::PRODUCT_NAME,'classification'=>'product_feature','docs_url'=>self::DOCS_URL,'runtime_verified'=>false,'live_calls_enabled'=>false];
    }
}
