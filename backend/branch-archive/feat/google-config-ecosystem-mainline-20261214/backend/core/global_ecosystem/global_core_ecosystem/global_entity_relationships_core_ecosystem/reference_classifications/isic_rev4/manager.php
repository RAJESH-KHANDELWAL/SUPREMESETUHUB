<?php
declare(strict_types=1);

namespace GlobalEntityRelationships\CORE\ReferenceClassifications\ISICRev4;

final class Manager
{
    private const SECTIONS = [
        ['code' => 'A', 'division_range' => '01-03', 'name' => 'Agriculture, forestry and fishing'],
        ['code' => 'B', 'division_range' => '05-09', 'name' => 'Mining and quarrying'],
        ['code' => 'C', 'division_range' => '10-33', 'name' => 'Manufacturing'],
        ['code' => 'D', 'division_range' => '35', 'name' => 'Electricity, gas, steam and air conditioning supply'],
        ['code' => 'E', 'division_range' => '36-39', 'name' => 'Water supply; sewerage, waste management and remediation activities'],
        ['code' => 'F', 'division_range' => '41-43', 'name' => 'Construction'],
        ['code' => 'G', 'division_range' => '45-47', 'name' => 'Wholesale and retail trade; repair of motor vehicles and motorcycles'],
        ['code' => 'H', 'division_range' => '49-53', 'name' => 'Transportation and storage'],
        ['code' => 'I', 'division_range' => '55-56', 'name' => 'Accommodation and food service activities'],
        ['code' => 'J', 'division_range' => '58-63', 'name' => 'Information and communication'],
        ['code' => 'K', 'division_range' => '64-66', 'name' => 'Financial and insurance activities'],
        ['code' => 'L', 'division_range' => '68', 'name' => 'Real estate activities'],
        ['code' => 'M', 'division_range' => '69-75', 'name' => 'Professional, scientific and technical activities'],
        ['code' => 'N', 'division_range' => '77-82', 'name' => 'Administrative and support service activities'],
        ['code' => 'O', 'division_range' => '84', 'name' => 'Public administration and defence; compulsory social security'],
        ['code' => 'P', 'division_range' => '85', 'name' => 'Education'],
        ['code' => 'Q', 'division_range' => '86-88', 'name' => 'Human health and social work activities'],
        ['code' => 'R', 'division_range' => '90-93', 'name' => 'Arts, entertainment and recreation'],
        ['code' => 'S', 'division_range' => '94-96', 'name' => 'Other service activities'],
        ['code' => 'T', 'division_range' => '97-98', 'name' => 'Activities of households as employers; undifferentiated goods- and services-producing activities of households for own use'],
        ['code' => 'U', 'division_range' => '99', 'name' => 'Activities of extraterritorial organizations and bodies'],
    ];

    public static function listSections(): array { return self::SECTIONS; }

    public static function getSection(string $code): ?array
    {
        $normalized = strtoupper(trim($code));
        foreach (self::SECTIONS as $section) {
            if ($section['code'] === $normalized) { return $section; }
        }
        return null;
    }

    public static function sourceSummary(): array
    {
        return [
            'classification_id' => 'UNSD-ISIC-REV4',
            'custodian' => 'United Nations Statistics Division',
            'version' => 'Rev.4',
            'broad_section_count' => count(self::SECTIONS),
            'detail_level' => 'SECTION',
            'coverage_status' => 'ALL_21_BROAD_SECTIONS; DIVISION_GROUP_CLASS_EXPANSION_PENDING',
            'is_universal_entity_taxonomy' => false,
            'source_url' => 'https://unstats.un.org/unsd/classifications/business-trade/desc/ISIC_Rev_4_publication/ISIC_Rev_4_publication.pdf',
            'classification_url' => 'https://unstats.un.org/unsd/classifications/unsdclassifications',
        ];
    }

    public static function status(): array
    {
        return [
            'success' => true, 'owner' => 'CORE',
            'classification_id' => 'UNSD-ISIC-REV4',
            'implementation_status' => 'REFERENCE_DATA_CURATED',
            'read_only' => true, 'section_count' => count(self::SECTIONS),
            'source_attributed' => true, 'complete_detailed_hierarchy' => false,
        ];
    }
}
