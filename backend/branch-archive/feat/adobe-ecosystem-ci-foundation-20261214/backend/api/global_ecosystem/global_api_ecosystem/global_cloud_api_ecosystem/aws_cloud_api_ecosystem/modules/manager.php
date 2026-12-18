<?php
/** Module discovery for Amazon Web Services Cloud API. */
declare(strict_types=1);
function aws_api_modules(): array { return ["providers","authentication","clients","endpoints","adapters","schemas","rate_limits","webhooks"]; }
