/*
* Verification of GasBadNftMarketplace
*/

using GasBadNftMarketplace as gasBadNftMarketPlace;
using NftMarketPlace as nftMarketPlace;

/*////////////////////////////////////////////////////
                        METHODS
////////////////////////////////////////////////////*/

methods {
    function getListing(address nftAddress, uint256 tokenId) external returns (INftMarketplace.Listing) envfree;
    function getProceeds(address seller) external returns (uint256) envfree;
     
    // use nftMock.safeTransferFrom OR nftMock2.safeTransferFrom for all safeTransferFrom calls
    // то есть использовать метод только из тех контрактов, которые объявлены в conf
    function _.safeTransferFrom(address,address,uint256) external => DISPATCHER(true);
    function _.onERC721Received(address,address,uint256,bytes) external => ALWAYS(1);
}


/*////////////////////////////////////////////////////
                    GHOST VARIABLES
////////////////////////////////////////////////////*/



ghost mathint listingUpdatesCount {
    init_state axiom listingUpdatesCount == 0;
}
ghost mathint log4Count {
    init_state axiom log4Count == 0;
}

// mapping(address -> mapping), который содержит mapping (uint256 -> struct)
// обозначаем тип / показываем откуда он берет переменную             // объявляем имя хука
hook Sstore s_listings[KEY address nftAddress][KEY uint256 tokenId].price uint price 
STORAGE {
    listingUpdatesCount = listingUpdatesCount + 1; 
}

hook LOG4(uint offset, uint length, bytes32 t1, bytes32 t2, bytes32 t3, bytes32 t4) {
    log4Count = log4Count + 1;
}

/*////////////////////////////////////////////////////
                        INVARIANTS
////////////////////////////////////////////////////*/

invariant anytime_mapping_updated_emit_event()
    listingUpdatesCount <= log4Count;


/*////////////////////////////////////////////////////
                        RULES
////////////////////////////////////////////////////*/

rule calling_any_function_should_result_in_each_contract_having_the_same_state(method f, method f2)
{
    require(f.selector == f2.selector);
    env e;
    calldataarg args;
    address listingAddress;
    uint256 tokenId;
    address seller;

    // убеждаемся что начальные данные совпадают
    require(gasBadNftMarketPlace.getProceeds(e, seller) == nftMarketPlace.getProceeds(e, seller));
    require(gasBadNftMarketPlace.getListing(e, listingAddress, tokenId).price == nftMarketPlace.getListing(e, listingAddress, tokenId).price);
    require(gasBadNftMarketPlace.getListing(e, listingAddress, tokenId).seller == nftMarketPlace.getListing(e, listingAddress, tokenId).seller);

    gasBadNftMarketPlace.f(e, args);
    nftMarketPlace.f2(e, args);

    // убеждаемся что конечные данные совпадают
    require(gasBadNftMarketPlace.getProceeds(e, seller) == nftMarketPlace.getProceeds(seller));
    require(gasBadNftMarketPlace.getListing(e, listingAddress, tokenId).price == nftMarketPlace.getListing(e, listingAddress, tokenId).price);
    require(gasBadNftMarketPlace.getListing(e, listingAddress, tokenId).seller == nftMarketPlace.getListing(e, listingAddress, tokenId).seller);

}