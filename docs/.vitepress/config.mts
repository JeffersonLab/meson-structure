import { defineConfig } from 'vitepress';
import lightbox from "vitepress-plugin-lightbox"


export default defineConfig({
    title: 'Meson Structure',
    description: 'Documentation for meson-structure analysis',
    base: '/meson-structure/',

    // Table fragments included by the structure-function pages
    srcExclude: ['**/structure-functions/tables/*.md'],

    head: [
        ['link', { rel: 'icon', type: 'image/png', href: '/favicon.png' }],
        ['meta', { name: 'viewport', content: 'width=device-width, initial-scale=1.0' }],
    ],

    // Enhanced theme configuration
    themeConfig: {
        // Logo (create a simple logo and place it in docs/public/)
        logo: '/logo.png',

        // Improved navigation
        nav: [
            { text: 'Home', link: '/' },
            {
                text: 'Resources',
                items: [
                    { text: 'Wiki', link: 'https://wiki.jlab.org/cuawiki/index.php/Meson_Structure_Functions' },
                    { text: 'Meetings', link: 'https://wiki.jlab.org/cuawiki/index.php/EIC_Meson_SF_Meeting_Material_and_Summaries' },
                    { text: 'Data', link: '/data' },
                    { text: 'GitHub', link: 'https://github.com/JeffersonLab/meson-structure' }
                ]
            },
        ],

        // Expanded sidebar with better organization
        sidebar: [
            {
                text: 'Getting Started',
                collapsed: false, // Ensure this is not collapsed
                items: [
                    { text: 'Landing', link: '/' },
                ]
            },
            {
                text: 'Data',
                link: '/data',
                items: [
                    { text: 'Data Access', link: '/data' },
                    { text: 'CSV Data', link: '/data-csv' },
                    { text: 'Campaigns', link: '/campaigns' },
                    { text: 'Backgrounds', link: '/background' },
                ]
            },
            {
                text: 'Structure functions',
                items: [
                    { text: 'Pion, tagged neutron', link: '/structure-functions/pion-neutron' },
                    { text: 'Kaon, tagged Λ', link: '/structure-functions/kaon-lambda' },
                ]
            },
            {
                text: 'Campaign 2027-01',
                link: '/campaign-2027-01/campaign-2027-01',
                collapsed: false,
                items: [
                    { text: 'Campaign page', link: '/campaign-2027-01/campaign-2027-01' },
                    { text: 'Generator kinematics', link: '/campaign-2027-01/eg-kinematics' },
                    { text: 'Generator by beam energy', link: '/campaign-2027-01/eg-beams-compare' },
                    { text: 'Generator DIS variables', link: '/campaign-2027-01/mc-dis' },
                    { text: 'Λ decays', link: '/campaign-2027-01/mcpart-lambda' },
                    { text: 'Acceptance', link: '/campaign-2027-01/acceptance' },
                    { text: 'Decay products by detector', link: '/campaign-2027-01/acceptance-detectors' },
                    { text: 'Reco DIS, every column', link: '/campaign-2027-01/reco-dis-all' },
                    { text: 'Reco DIS, 1D', link: '/campaign-2027-01/reco-dis-1d' },
                    { text: 'Reco against true, 2D', link: '/campaign-2027-01/reco-dis-2d' },
                    { text: 'Scattered electron', link: '/campaign-2027-01/scattered-electron' },
                    { text: '−t from the Λ', link: '/campaign-2027-01/t-analysis' },
                    { text: 'Beam direction and −t', link: '/campaign-2027-01/beam-t-error' },
                    { text: 'Λ → n π⁰ candidates', link: '/campaign-2027-01/zdc-lambda' },
                    { text: 'π-n: generator DIS variables', link: '/campaign-2027-01/pi-n-mc-dis' },
                    { text: 'π-n: reco DIS, every column', link: '/campaign-2027-01/pi-n-reco-dis-all' },
                    { text: 'π-n: reco DIS, 1D', link: '/campaign-2027-01/pi-n-reco-dis-1d' },
                    { text: 'π-n: reco against true, 2D', link: '/campaign-2027-01/pi-n-reco-dis-2d' },
                    { text: 'π-n: scattered electron', link: '/campaign-2027-01/pi-n-scattered-electron' },
                    { text: 'π-n: neutron candidates', link: '/campaign-2027-01/zdc-neutron' },
                ]
            },
            {
                // The two latest campaigns are shown here; older campaigns stay
                // reachable via the Campaigns page (/campaigns).
                text: 'Campaign 2026-12',
                link: '/campaign-2026-12/campaign-2026-12',
                collapsed: true,
                items: [
                    { text: 'Campaign page', link: '/campaign-2026-12/campaign-2026-12' },
                    { text: 'Generator kinematics', link: '/campaign-2026-12/eg-kinematics' },
                    { text: 'Generator by beam energy', link: '/campaign-2026-12/eg-beams-compare' },
                    { text: 'Generator DIS variables', link: '/campaign-2026-12/mc-dis' },
                    { text: 'Λ decays', link: '/campaign-2026-12/mcpart-lambda' },
                    { text: 'Acceptance', link: '/campaign-2026-12/acceptance' },
                    { text: 'Decay products by detector', link: '/campaign-2026-12/acceptance-detectors' },
                    { text: 'Reco DIS, every column', link: '/campaign-2026-12/reco-dis-all' },
                    { text: 'Reco DIS, 1D', link: '/campaign-2026-12/reco-dis-1d' },
                    { text: 'Reco against true, 2D', link: '/campaign-2026-12/reco-dis-2d' },
                    { text: 'Scattered electron', link: '/campaign-2026-12/scattered-electron' },
                    { text: '−t from the Λ', link: '/campaign-2026-12/t-analysis' },
                    { text: 'Beam direction and −t', link: '/campaign-2026-12/beam-t-error' },
                    { text: 'Λ → n π⁰ in the ZDC', link: '/campaign-2026-12/multicalo-lambda' },
                ]
            },

            {
                text: 'Analysis',
                link: '/analysis',
                items: [
                    { text: 'Analysis', link: '/analysis' },
                    { text: 'MC Variables', link: '/mc-variables' },
                    { text: 'EDM4EIC Tree', link: '/edm4eic-tree' },
                    { text: 'EDM4EIC Diagram', link: '/edm4eic-diagram' },
                    { text: 'EDM4HEP Tree', link: '/edm4hep-tree' },
                ]
            },
            {
                text: 'Learning',
                link: '/tutorials',
                items: [
                    { text: 'Resources', link: '/learning'},
                    { text: 'Tutorials', link: '/tutorials/'},
                    { text: '&nbsp;&nbsp;&nbsp;&nbsp;Python CSV', link: '/tutorials/py-csv' },
                    { text: '&nbsp;&nbsp;&nbsp;&nbsp;Python EDM4EIC', link: '/tutorials/py-edm4eic-uproot' },
                    { text: '&nbsp;&nbsp;&nbsp;&nbsp;C++ EDM4EIC', link: '/tutorials/cpp-edm4eic' },
                    { text: '&nbsp;&nbsp;&nbsp;&nbsp;IFarm jobs', link: '/tutorials/ifarm' }
                ]
            },
            {
                text: 'Other',
                items: [
                    { text: 'Λ toy-model', link: '/interactive-lambda-acceptance' },
                    { text: 'Publications', link: '/publications' },
                    { text: 'Dynamic plots', link: '/eg-dynamic-plots' },
                    { text: 'Decay plots', link: '/plots' },
                    { text: 'Manage website', link: '/manage-website' },
                ]
            }
        ],

        // Footer customization
        footer: {
            message: 'Released under the MIT License.',
            copyright: 'Copyright © 2025 Meson Structure Collaboration'
        },

        // Social links
        socialLinks: [
            { icon: 'github', link: 'https://github.com/JeffersonLab/meson-structure' }
        ],

        // Search configuration
        search: {
            provider: 'local'
        },

        // Layout customization for large screens
        outline: {
            level: [2, 3],
            label: 'On this page'
        },

        // Additional helpful features
        editLink: {
            pattern: 'https://github.com/JeffersonLab/meson-structure/edit/main/docs/:path',
            text: 'Edit this page on GitHub'
        },

        // Dark/Light theme toggle (enabled by default)
        appearance: true
    },

    markdown: {
        config: (md) => {
            md.use(lightbox, {});
        }
    },

    // Fix layout issues on large screens
    vite: {
        css: {
            preprocessorOptions: {
                scss: {
                    additionalData: `
            // Add any global SCSS variables here
          `
                }
            }
        }
    }
});