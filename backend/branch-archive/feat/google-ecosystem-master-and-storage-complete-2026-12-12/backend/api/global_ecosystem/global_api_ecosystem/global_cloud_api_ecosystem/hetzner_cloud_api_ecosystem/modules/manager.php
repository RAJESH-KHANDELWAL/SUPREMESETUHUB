<?php
/** Module discovery for Hetzner Cloud API. */
declare(strict_types=1);
function hetzner_api_modules(): array { return ["providers","authentication","clients","endpoints","adapters","schemas","rate_limits","webhooks"]; }
