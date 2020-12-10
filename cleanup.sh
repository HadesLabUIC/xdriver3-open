#!/bin/bash

# Cleanup script for dirt browser profiles, proxy intercomm files and evasion payload files

rm -r ./browsers/config/chrome_profiles/*-*
rm -r ./browsers/config/opera_profiles/*-*
rm -r ./browsers/config/firefox_profiles/*-*

rm ./xutils/proxy/intercomm/*-*
rm ./evasion/payloads/*-*
