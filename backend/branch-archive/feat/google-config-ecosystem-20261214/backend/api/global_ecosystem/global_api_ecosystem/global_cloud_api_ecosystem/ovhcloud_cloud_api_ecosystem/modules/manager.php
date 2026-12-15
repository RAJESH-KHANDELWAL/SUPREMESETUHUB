<?php
/** Module discovery for OVHcloud Cloud API. */
declare(strict_types=1);
function ovhcloud_api_modules(): array { return ["providers","authentication","clients","endpoints","adapters","schemas","rate_limits","webhooks"]; }
