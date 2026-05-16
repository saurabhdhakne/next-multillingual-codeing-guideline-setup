import { getRequestConfig } from 'next-intl/server';
import { SUPPORTED_LOCALES, DEFAULT_LOCALE } from '@constants/locales';
import type { Locale } from '@constants/locales';

export default getRequestConfig(async ({ requestLocale }) => {
    let locale = await requestLocale;
    if (!locale || !SUPPORTED_LOCALES.includes(locale as Locale)) {
        locale = DEFAULT_LOCALE;
    }
    return {
        locale,
        messages: (await import(`../locale/${locale}.json`)).default,
    };
});