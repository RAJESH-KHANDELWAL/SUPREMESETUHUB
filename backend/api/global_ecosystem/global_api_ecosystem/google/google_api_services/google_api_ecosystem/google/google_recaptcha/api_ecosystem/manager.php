<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleRecaptchaManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_recaptcha");
    }
}

function google_google_recaptcha_api_manager(): GoogleApiGoogleRecaptchaManager
{
    return new GoogleApiGoogleRecaptchaManager();
}
