<?php
/**
 * Adobe official product catalogue snapshot.
 *
 * Source: https://www.adobe.com/products/catalog.html
 * Adobe states nearly 100 products and the page currently renders 100 results.
 * This is a visible-name snapshot, not a guarantee of every SKU, plan or legacy edition.
 */
final class AdobeOfficialProductCatalog
{
    public const SOURCE_URL = 'https://www.adobe.com/products/catalog.html';
    public const SOURCE_SCOPE = 'Adobe official product catalogue (All results)';
    public const SOURCE_DISPLAYED_RESULT_COUNT = 100;
    public const CATALOGUE_SNAPSHOT_DATE = '2026-11-30';

    public const PRODUCT_NAMES = [
        "Creative Cloud Pro",
        "Acrobat Pro",
        "Photoshop",
        "Premiere",
        "Illustrator",
        "Adobe Stock AI Studio",
        "Adobe Express",
        "Adobe Firefly",
        "After Effects",
        "Lightroom",
        "InDesign",
        "Acrobat Studio",
        "AI Assistant for Acrobat",
        "Animate",
        "Dreamweaver",
        "Adobe Substance 3D Stager",
        "Adobe Substance 3D Painter",
        "Adobe Substance 3D Sampler",
        "Adobe Substance 3D Designer",
        "Adobe Substance 3D Modeler",
        "Audition",
        "InCopy",
        "Photoshop Express",
        "Acrobat Standard",
        "Acrobat Reader",
        "Acrobat PDF Pack",
        "Acrobat Export PDF",
        "Acrobat Sign",
        "Adobe Scan",
        "Acrobat Pro 2024",
        "Photoshop Elements & Premiere Elements 2027",
        "Premiere Elements 2027",
        "Photoshop Elements 2027",
        "Frame.io",
        "AI Assistant for Experience Cloud",
        "Lightroom Classic",
        "Adobe Fresco",
        "InDesign Server",
        "FrameMaker",
        "FrameMaker Publishing Server",
        "ColdFusion Standard",
        "ColdFusion Enterprise",
        "ColdFusion Builder",
        "Adobe PDF Print Engine",
        "Character Animator",
        "Portfolio",
        "Target",
        "Real-Time Customer Data Platform",
        "Real-Time Customer Data Platform Collaboration",
        "Product Analytics",
        "Mix Modeler",
        "Marketo Engage",
        "Adobe Learning Manager",
        "Journey Orchestration",
        "Intelligent Services",
        "Experience Manager Cloud Service",
        "Journey Optimizer B2B Edition",
        "Workfront",
        "Adobe GenStudio",
        "Adobe GenAI",
        "Adobe Fonts",
        "RoboHelp",
        "RoboHelp Server",
        "Technical Communication Suite",
        "Type",
        "Adobe Captivate",
        "Captivate Classic",
        "Capture",
        "Adobe Connect",
        "Adobe Presenter Video Express",
        "Content Server",
        "Media Server Extended",
        "Media Server 5 Standard",
        "Media Server 5 Professional",
        "Media Server on Amazon Web Services",
        "Digital Editions",
        "Adobe Embedded Print Engine",
        "HTTP Dynamic Streaming",
        "Adobe PostScript",
        "Behance",
        "Bridge",
        "Media Encoder",
        "Adobe Color",
        "Mixamo",
        "Experience Manager",
        "Experience Platform",
        "Experience Manager Assets",
        "Adobe Experience Manager Guides",
        "Experience Manager Sites",
        "Experience Manager Forms",
        "Experience Manager Screens",
        "Audience Manager",
        "Campaign",
        "Customer Journey Analytics",
        "Advertising",
        "Commerce",
        "Journey Optimizer",
        "Marketo Measure",
        "Real-Time Customer Data Platform Connections",
        "Analytics",
    ];

    public static function getCatalog(): array
    {
        return array_map(
            static fn(string $name): array => [
                'name' => $name,
                'vendor' => 'Adobe',
                'source_url' => self::SOURCE_URL,
                'catalogue_snapshot_date' => self::CATALOGUE_SNAPSHOT_DATE,
                'api_status' => 'NOT_ASSESSED',
            ],
            self::PRODUCT_NAMES
        );
    }
}
