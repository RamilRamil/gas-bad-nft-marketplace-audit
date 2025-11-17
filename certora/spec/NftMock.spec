/*
* Verifying the NftMock
*/

using NftMock as nft;

methods {
    function totalSupply() external returns uint256 envfree;
    function mint() external;
    function balanceOf(address) external returns uint256 envfree;
}

invariant totalSupplyIsNeverNegative() 
    totalSupply() >= 0;

rule mintingMintsOneNft() {
    //Arrange
    env e;
    address minter;

    require e.msg.value == 0;
    require e.msg.sender == minter;
    mathint totalSupplyBefore = nft.balanceOf(minter);
    //Act
    currentContract.mint(e);
    //Assert
    assert to_mathint(nft.balanceOf(minter)) == balanceBefore + 1, "Only one NFT should be minted";
}

rule sanity {
    satisfy true;
}