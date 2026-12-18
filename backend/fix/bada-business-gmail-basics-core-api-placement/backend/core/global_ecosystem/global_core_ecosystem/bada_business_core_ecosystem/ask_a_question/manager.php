<?php
declare(strict_types=1);
/** Dedicated CORE metadata facade for Bada Business link ask_a_question. */
final class BadaBusinessCoreLinkAskAQuestionManager {
    public static function getLinkId(): string { return 'ask_a_question'; }
    public static function status(): array { return ['success'=>true, 'link_id'=>self::getLinkId(), 'catalogue'=>'BADA_BUSINESS_LINK_REGISTRY', 'mode'=>'READ_ONLY']; }
}
