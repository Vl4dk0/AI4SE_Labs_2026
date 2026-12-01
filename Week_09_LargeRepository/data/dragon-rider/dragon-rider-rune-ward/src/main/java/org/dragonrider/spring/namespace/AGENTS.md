# dragon-rider-rune-ward/src/main/java/org/dragonrider/spring/namespace

Parsers for the `http://www.dragon-rider.org/schema/springns` XML namespace.

## Files

- `DragonRiderNameSpaceHandler.java`: registers parsers for `dragonrider` and `property-placeholder`.
- `DragonRiderBeanDefinitionParser.java`: builds a `DragonRider` bean; `fileName` loads `InMemoryRelicVault` and `InMemoryPropertyStore`; `authManager` becomes a bean reference.
- `DRAGONRIDERPlaceHolderBeanDefinitionParser.java`: registers `DragonRiderPropertiesPlaceHolderConfigurer` referencing bean `dragonrider`, order 2.
- `DragonRiderNameSpaceConstants.java`: tag, attribute and bean id names.
- `package-info.java`: package Javadoc.

## Notes

- Likely defects: the XSD declares element `dragon-rider` but the handler registers `dragonrider`; the parser sets property `relicvault` but `DragonRider` has `setRelicVault`; the placeholder parser sets `dragonrider` but the configurer's setter is `setDragonRider`. Property names are case-sensitive.
